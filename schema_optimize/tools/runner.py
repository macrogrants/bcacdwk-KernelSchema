"""Local file handling and bounded Claude writing into isolated candidates. No public API."""
from __future__ import annotations

import argparse
from copy import deepcopy
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import signal
import subprocess
import sys
import time

CHECKOUT = Path(__file__).resolve().parents[2]
DEFAULT_MODEL = "qwen3.8-max[1m]"
CONNECTION = {
    "ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS",
    "HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "NO_PROXY", "http_proxy", "https_proxy", "all_proxy", "no_proxy",
    "NODE_EXTRA_CA_CERTS", "SSL_CERT_FILE", "SSL_CERT_DIR",
}
DOC_NAMES = (
    "0.common.md", "1.contract.algorithm_requirement.md", "2.contract.hardware_specification.md",
    "3.design.math_reshape.md", "4.design.work_schedule.md", "5.design.tile_pipeline.md", "6.realization.md",
)
PROTECTED = ("schema_extract", "schema_docs", "schema_template", "schema_wiki", "kernel_wiki")
MAX_INPUT_BYTES = 64 * 1024 * 1024
MAX_PROMPT_BYTES = 16 * 1024 * 1024


class Failure(Exception):
    def __init__(self, reason, message, *, repairable=True):
        super().__init__(message)
        self.reason = reason
        self.repairable = repairable


class Interrupted(Exception):
    pass


def strict_json(text):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError("duplicate JSON key")
            result[key] = value
        return result
    return json.loads(text, object_pairs_hook=pairs,
                      parse_constant=lambda value: (_ for _ in ()).throw(ValueError("non-finite JSON")))


def atomic_json(path, value):
    temporary = path.with_name(path.name + ".tmp")
    data = json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    with temporary.open("w", encoding="utf-8") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(temporary, path)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def no_links(path):
    path = Path(os.path.abspath(path))
    if any(part.is_symlink() for part in (path, *path.parents)):
        raise Failure("needs_input", f"Symlinks are not accepted as materials: {path}")
    return path


def input_path(value):
    path = no_links(Path(value).expanduser())
    if not path.exists():
        raise Failure("needs_input", f"Input is missing: {path}")
    forbidden = [Path.home() / name for name in (".claude", ".codex", ".ssh", ".aws")]
    if os.environ.get("CLAUDE_CONFIG_DIR"):
        forbidden.append(Path(os.environ["CLAUDE_CONFIG_DIR"]).expanduser().resolve())
    if any(path == directory or directory in path.parents for directory in forbidden):
        raise Failure("needs_input", "Authentication directories are not writing materials")
    return path


def regular_files(directory, *, exclude_git=False):
    files = []
    for current, dirs, names in os.walk(directory, followlinks=False):
        if exclude_git:
            dirs[:] = [name for name in dirs if name != ".git"]
            names = [name for name in names if name != ".git"]
        for name in dirs + names:
            item = no_links(Path(current) / name)
            if item.is_file():
                files.append(item)
            elif not item.is_dir():
                raise Failure("needs_input", f"Material must be an ordinary file: {item}")
    return sorted(files)


def git_provenance(source, data):
    """Describe only a locally verified commit whose blob equals the fixed bytes."""
    root = next((parent for parent in source.parents if (parent / ".git").exists()), None)
    if root is None:
        return {"status": "not_in_repository"}
    environment = {"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "LANG": "C.UTF-8",
                   "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull,
                   "GIT_OPTIONAL_LOCKS": "0", "GIT_NO_REPLACE_OBJECTS": "1",
                   "GIT_NO_LAZY_FETCH": "1", "GIT_TERMINAL_PROMPT": "0", "GIT_ALLOW_PROTOCOL": ""}

    def git(*arguments):
        try:
            result = subprocess.run(["git", "--literal-pathspecs", "-C", str(root), *arguments],
                                    stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                    env=environment, timeout=10, shell=False)
        except (OSError, subprocess.TimeoutExpired):
            return None
        return result.stdout if result.returncode == 0 else None

    if git("rev-parse", "--show-toplevel") != os.fsencode(root) + b"\n":
        return {"status": "unavailable"}
    revision = git("rev-parse", "--verify", "--end-of-options", "HEAD^{commit}")
    if revision is None or not re.fullmatch(rb"[0-9a-f]{40}(?:[0-9a-f]{24})?\n", revision):
        return {"status": "unavailable"}
    commit = revision.decode("ascii").strip()
    relative = source.relative_to(root).as_posix()
    facts = {"repository": root.name, "commit": commit, "path": relative}
    if root.name == "KernelSchema":
        from schema_template.tools.rules.values import _matches_repository
        config = git("config", "--null", "--show-scope", "--get-all", "remote.origin.url")
        fields = (config or b"").split(b"\0")
        origins = {}
        for scope, url in zip(fields[::2], fields[1::2]):
            origins.setdefault(scope, os.fsdecode(url))
        origin = origins.get(b"worktree", origins.get(b"local"))
        if not _matches_repository(root, origin, root.name):
            del facts["repository"]
    tree = git("ls-tree", "-l", "-z", "--full-tree", commit, "--", relative)
    if tree is None:
        return {**facts, "status": "unavailable"}
    entries = {name: metadata.split() for entry in tree.split(b"\0") if entry
               for metadata, _, name in (entry.partition(b"\t"),)}
    entry = entries.get(os.fsencode(relative))
    if entry is None:
        return {**facts, "status": "absent_from_commit"}
    if len(entry) != 4 or entry[0] not in {b"100644", b"100755"} or entry[1] != b"blob":
        return {**facts, "status": "not_a_regular_blob"}
    facts["blob"] = entry[2].decode("ascii")
    if entry[3] != str(len(data)).encode("ascii"):
        return {**facts, "status": "different_bytes"}
    committed = git("cat-file", "blob", facts["blob"])
    if committed is None:
        return {**facts, "status": "unavailable"}
    if committed != data:
        return {**facts, "status": "different_bytes"}
    if "repository" not in facts or not re.fullmatch(r"[^@<>:\s]+", root.name):
        return {**facts, "status": "unusable_repository_identity"}
    return {**facts, "status": "verified", "locator": f"{root.name}@{commit}:{relative}"}


class Inputs:
    """One fixed byte snapshot; locators continue to name their original context."""
    def __init__(self, out):
        self.out = out
        self.root = out / "input"
        self.root.mkdir()
        self.records = {}
        self.total = 0
        self.bindings = {}

    def save(self):
        atomic_json(self.root / "manifest.json", {
            "files": list(self.records.values()), "bindings": self.bindings,
        })

    def file(self, source, destination=None):
        source = input_path(source)
        if not source.is_file():
            raise Failure("needs_input", f"Expected a file: {source}")
        before = source.stat()
        if str(source) not in self.records and before.st_size + self.total > MAX_INPUT_BYTES:
            raise Failure("needs_input", "Material exceeds the 64 MiB local snapshot limit; nothing was truncated")
        data = source.read_bytes()
        after = source.stat()
        if (before.st_dev, before.st_ino, before.st_mtime_ns, before.st_size) != (
                after.st_dev, after.st_ino, after.st_mtime_ns, after.st_size) or data != source.read_bytes():
            raise Failure("input_changed", f"Material changed while being fixed: {source}")
        digest = sha(data)
        old = self.records.get(str(source))
        if old and old["sha256"] != digest:
            raise Failure("input_changed", f"Material changed during input collection: {source}")
        if old and destination is None:
            return self.out / old["snapshot"]
        if destination is None:
            destination = self.root / "materials" / f"{len(self.records) + 1:04d}" / source.name
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(data)
        if not old:
            self.total += len(data)
        self.records[str(source)] = {"source": str(source), "snapshot": str(destination.relative_to(self.out)),
                                     "sha256": digest, "bytes": len(data), "git": git_provenance(source, data)}
        self.save()
        return destination

    def tree(self, source, label, *, exclude_git=False):
        source = input_path(source)
        destination = self.root / label
        if source.is_file():
            return self.file(source, destination / source.name)
        files = regular_files(source, exclude_git=exclude_git)
        if not files:
            raise Failure("needs_input", f"Empty input directory: {source}")
        destination.mkdir(parents=True)
        before = {str(p.relative_to(source)): sha(p.read_bytes()) for p in files}
        for path in files:
            self.file(path, destination / path.relative_to(source))
        after = {str(p.relative_to(source)): sha(p.read_bytes()) for p in regular_files(source, exclude_git=exclude_git)}
        if before != after or tree_hashes(destination) != before:
            raise Failure("input_changed", f"Directory changed while being fixed: {source}")
        return destination

    def closure(self, source, seen=None, *, feedback_entries=(), ordinary=()):
        """Fix explicit local links, resolving all feedback references at their source."""
        seen = set() if seen is None else seen
        source = input_path(source)
        if source in seen:
            return
        seen.add(source)
        if source in ordinary and source not in feedback_entries:
            if source.is_dir():
                seen.update(member for member in ordinary if member.is_relative_to(source))
            return  # Already fixed as an intact package; retain its membership in this closure.
        if source.is_dir():
            # Directory material includes all helpers and build sources.
            for item in regular_files(source, exclude_git=True):
                self.closure(item, seen, feedback_entries=feedback_entries, ordinary=ordinary)
            return
        snapshot = self.file(source)
        try:
            content = snapshot.read_text(encoding="utf-8")
        except UnicodeError:
            return
        references = []
        if source.suffix == ".json":
            try:
                value = strict_json(content)
            except ValueError:
                value = None
            path_keys = {"path", "schema", "kernel", "feedback", "notes", "request", "response", "source_path",
                         "request_path", "response_path", "feedback_path", "notes_path", "kernel_path", "archive"}
            def walk(item, binding=False):
                if isinstance(item, dict):
                    for key, part in item.items():
                        if (key in path_keys and isinstance(part, str) and "\n" not in part
                                and (binding or (source.parent / part).exists() or "/" in part or re.search(r"\.(?:json|md|txt|ya?ml|py|cu|cpp)$", part))):
                            references.append((part, key != "path" or binding))
                        else:
                            walk(part, binding=key in {"schema", "kernel"})
                elif isinstance(item, list):
                    for part in item:
                        walk(part)
            if source in feedback_entries and isinstance(value, dict):
                value = {key: item for key, item in value.items() if key != "materials"}
            walk(value)
        if source.suffix in {".md", ".txt"}:
            from schema_template.tools.schema import wiki_directory
            references.extend((match, True) for match in re.findall(r"\[[^\]]*\]\(([^)]+)\)", content))
            references.extend((match, False) for match in re.findall(r"`([^`\n]+)`", content)
                              if "/" in match or re.search(r"\.(?:py|json|ya?ml|md|cu|cpp)$", match))
            references = [(value, required) for value, required in references
                          if wiki_directory(value.strip().strip("<>"), checkout=CHECKOUT) is None]
        for value, required in references:
            value = value.strip().strip("<>").split("#", 1)[0]
            if not value or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", value) or "@" in value or "*" in value:
                continue
            path = Path(value).expanduser()
            path = path if path.is_absolute() else source.parent / path
            if path.exists():
                self.closure(path, seen, feedback_entries=feedback_entries, ordinary=ordinary)
            elif required:
                raise Failure("needs_input", f"Missing local material referenced by {source}: {value}")

    def schema(self, source, label):
        from schema_template.tools import schema as template
        source = input_path(source)
        directory = source if source.is_dir() else source.parent
        files, documents = template.read_directory(directory, include_dispatch=True)
        expected = {files[name].name: doc.source_sha256 for name, doc in documents.items()}
        if source.is_file() and source not in files.values():
            raise Failure("needs_input", f"--schema requires a node or its dispatch.yaml: {source}")
        notices = []
        resolved = template.validate_documents(files, documents, notices=notices)
        template.validate_local_repositories(files, documents)
        target = self.tree(directory, label, exclude_git=True)
        for location in (directory, target):
            if schema_hashes(location) != expected:
                raise Failure("input_changed", f"Schema changed while fixing the validated directory: {location}")
        views = {name: {"effective_yaml": template.effective_yaml(resolved, name),
                        "source_manifest": resolved.source_manifest(name), "origins": resolved.origins_dict(name),
                        "effective_identity": resolved.effective_identity(name)} for name in resolved.source_files}
        self.bindings[label] = {"source": str(directory), "snapshot": str(target.relative_to(self.out)),
                                "files": expected, "nodes": views}
        self.save()
        return target, resolved, notices

    def text(self, paths):
        sections = []
        records = {self.out / item["snapshot"]: item for item in self.records.values()}
        for path in dict.fromkeys(paths):
            path = Path(path)
            try:
                content = path.read_text(encoding="utf-8")
            except UnicodeError as exc:
                raise Failure("needs_input", f"Required text material is not UTF-8: {path}") from exc
            record = records.get(path)
            provenance = "" if record is None else (
                "Original source (locator context only): " + record["source"] + "\n" +
                "Host Git byte verification: " + json.dumps(record["git"], ensure_ascii=False) + "\n")
            if path.is_relative_to(self.root / "reference"):
                provenance = "Supplementary reference (see bindings.references)\n" + provenance
            sections.append(f"\n{provenance}--- COMPLETE FILE {path} ---\n{content}\n--- END FILE ---\n")
        text = "".join(sections)
        if len(text.encode()) > MAX_PROMPT_BYTES:
            raise Failure("needs_input", "Required text exceeds the 16 MiB request limit; nothing was truncated")
        return text


def connection_environment(effort):
    # Do not relocate HOME or login state. Only connection fields bypass settings suppression.
    environment = {key: os.environ[key] for key in ("PATH", "HOME", "CLAUDE_CONFIG_DIR", "XDG_CONFIG_HOME",
                                                    "XDG_CACHE_HOME", "TMPDIR") if key in os.environ}
    environment.setdefault("HOME", str(Path.home()))
    environment.setdefault("PATH", "/usr/bin:/bin")
    source = Path(environment.get("CLAUDE_CONFIG_DIR", str(Path(environment["HOME"]) / ".claude"))).expanduser()
    settings = source / "settings.json"
    try:
        configured = strict_json(settings.read_bytes()).get("env", {}) if settings.exists() else {}
        if not isinstance(configured, dict):
            raise ValueError("env must be an object")
        for key in CONNECTION:
            value = os.environ.get(key, configured.get(key))
            if value is not None:
                if not isinstance(value, str):
                    raise ValueError("connection values must be strings")
                environment[key] = value
    except (OSError, ValueError, AttributeError) as exc:
        raise Failure("needs_input", "Cannot read the existing Claude connection configuration") from exc
    environment.update(LANG="C.UTF-8", LC_ALL="C.UTF-8", CLAUDE_CODE_EFFORT_LEVEL=effort,
                       CLAUDE_CODE_SAFE_MODE="1", CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1",
                       DISABLE_AUTOUPDATER="1", CLAUDE_CODE_MAX_OUTPUT_TOKENS="128000")
    return environment


def command(args, output_schema, read_dirs, candidate=None):
    tools = ["Read", "Glob", "Grep"] + (["Write", "Edit"] if candidate else [])
    allowed = ["Read", "Glob", "Grep"]
    denied = ["Bash", "Agent", "Task", "Skill", "WebFetch", "WebSearch"]
    if candidate:
        # Native // rules are absolute; a single * matches one path component.
        literal = re.sub(r"([\\*?\[\]{}()!,])", r"\\\1", str(candidate))
        allowed.extend(f"{tool}(/{literal}/{name})" for tool in ("Write", "Edit")
                       for name in ("*.yaml", "*.yml"))
    settings = {"disableAllHooks": True, "permissions": {"allow": allowed}}
    if candidate:
        settings["permissions"]["deny"] = [f"{tool}(/{literal}/dispatch.yml)" for tool in ("Write", "Edit")]
    if not candidate:
        denied += ["Edit", "Write"]
    result = ["claude", "-p", "--model", args.model, "--effort", args.effort,
              "--output-format", "stream-json", "--verbose", "--json-schema", json.dumps(output_schema),
              "--safe-mode", "--restricted", "--disable-slash-commands", "--no-chrome", "--setting-sources", "",
              "--strict-mcp-config", "--mcp-config", '{"mcpServers":{}}', "--settings", json.dumps(settings),
              "--permission-mode", "dontAsk", "--permission-prompts", "none", "--tools", ",".join(tools),
              "--disallowedTools", ",".join(denied), "--no-session-persistence"]
    for directory in sorted(set(map(str, read_dirs))):
        result.extend(("--add-dir", directory))
    return result


def grep_content_hits(arguments, content):
    """Retain only DOC paths/counts from numbered, nonempty native Grep matches."""
    if arguments.get("output_mode") != "content":
        return []
    if isinstance(content, str):
        parts = [content]
    elif isinstance(content, list):
        parts = [part["text"] for part in content if isinstance(part, dict)
                 and part.get("type") == "text" and isinstance(part.get("text"), str)]
    else:
        return []
    counts = {}
    for part in parts:
        for line in part.splitlines():
            # A ':' marks a match; '-' marks context. Names/counts/status text
            # cannot establish that the writer received a DOC body line.
            match = re.fullmatch(r"(?:([1-9][0-9]*)|(.+\.md):[1-9][0-9]*):(.*\S.*)", line)
            if not match:
                continue
            path = match[2] or arguments.get("path")
            if isinstance(path, str) and Path(path).name in DOC_NAMES[1:]:
                counts[path] = counts.get(path, 0) + 1
    return [{"path": path, "lines": count} for path, count in sorted(counts.items())]


def has_doc_read(reads, out, docs):
    """Require this call's successful Read or path-bound Grep body evidence."""
    for record in reads:
        if record.get("status") != "completed":
            continue
        arguments = record.get("input", {})
        if record.get("tool") == "Read":
            path = arguments.get("file_path")
            if isinstance(path, str) and (out / path).resolve() in docs:
                return True
        if record.get("tool") != "Grep" or arguments.get("output_mode") != "content":
            continue
        scope = arguments.get("path", ".")
        if not isinstance(scope, str):
            continue
        scope = (out / scope).resolve()
        for hit in record.get("content_hits", []):
            path = hit.get("path")
            if not isinstance(path, str) or type(hit.get("lines")) is not int or hit["lines"] <= 0:
                continue
            # Native paths can be absolute, cwd-relative, or relative to the
            # searched directory. A match must remain inside the requested scope.
            paths = {(out / path).resolve(), (scope / path).resolve()}
            if any(doc in paths and (scope == doc or scope in doc.parents) for doc in docs):
                return True
    return False


def parse_stream(stdout, stderr, returncode):
    draft = {"final_answer": None, "structured_output": None, "reads": [], "session_ids": [],
             "returncode": returncode, "diagnostics": [], "stderr": stderr, "writes": [],
             "public_status": {"assistant_messages": 0}, "errors": []}
    tools, terminal = {}, None
    final_text = []
    for line in stdout.splitlines():
        if not line.strip():
            continue
        try:
            event = strict_json(line)
        except ValueError:
            draft["diagnostics"].append("Non-JSON output from Claude")
            continue
        if not isinstance(event, dict):
            draft["diagnostics"].append("Unexpected Claude event")
            continue
        if event.get("session_id") and event["session_id"] not in draft["session_ids"]:
            draft["session_ids"].append(event["session_id"])
        if event.get("type") == "assistant":
            message = event.get("message", {})
            draft["public_status"]["assistant_messages"] += 1
            for key in ("model", "stop_reason", "usage"):
                if key in message:
                    draft["public_status"]["last_" + key] = message[key]
            if event.get("error"):
                draft["errors"].append(event["error"])
            chunks = message.get("content", [])
            final_text = [item["text"] for item in chunks if item.get("type") == "text"]
            for item in chunks:
                if item.get("type") != "tool_use":
                    continue
                name = item.get("name")
                if name not in {"Read", "Glob", "Grep", "Write", "Edit", "StructuredOutput"}:
                    draft["diagnostics"].append(f"Unexpected tool: {name}")
                if name in {"Read", "Glob", "Grep"}:
                    record = {"tool": name, "input": item.get("input", {}), "status": "requested"}
                    draft["reads"].append(record)
                    tools[item.get("id")] = record
                elif name in {"Write", "Edit"}:
                    record = {"tool": name, "input": {"file_path": item.get("input", {}).get("file_path")},
                              "status": "requested"}
                    draft["writes"].append(record)
                    tools[item.get("id")] = record
        if event.get("type") == "user":
            for item in event.get("message", {}).get("content", []):
                if item.get("type") == "tool_result" and item.get("tool_use_id") in tools:
                    record = tools[item["tool_use_id"]]
                    record["status"] = "error" if item.get("is_error") else "completed"
                    if record["tool"] == "Grep" and not item.get("is_error"):
                        record["content_hits"] = grep_content_hits(record["input"], item.get("content"))
                    if item.get("is_error"):
                        content = item.get("content", "")
                        record["error"] = content if isinstance(content, str) else [
                            part.get("text", "") for part in content if isinstance(part, dict) and part.get("type") == "text"]
        if event.get("type") == "error":
            draft["diagnostics"].append("Claude reported an error event")
            draft["errors"].append({key: event[key] for key in ("code", "message", "error") if key in event})
        if event.get("type") == "result":
            if terminal is not None:
                draft["diagnostics"].append("Multiple terminal results")
            terminal = event
    draft["final_answer"] = terminal.get("result") if terminal and "result" in terminal else "\n".join(final_text)
    if terminal:
        draft["structured_output"] = terminal.get("structured_output")
        draft["public_status"]["terminal"] = {key: terminal[key] for key in (
            "subtype", "is_error", "errors", "terminal_reason", "num_turns", "duration_ms", "duration_api_ms",
            "usage", "modelUsage", "total_cost_usd") if key in terminal}
    if (returncode != 0 or not terminal or terminal.get("subtype") != "success"
            or terminal.get("is_error") is not False or terminal.get("errors")
            or terminal.get("interrupted_by_shutdown") or terminal.get("deferred_tool_use")
            or terminal.get("queued_turn_count", 0) or terminal.get("terminal_reason") not in (None, "completed")):
        draft["diagnostics"].append("Claude did not finish a successful response")
    return draft


def stop_process(process):
    try:
        os.killpg(process.pid, signal.SIGTERM)
    except ProcessLookupError:
        pass
    try:
        output = process.communicate(timeout=3)
    except subprocess.TimeoutExpired:
        os.killpg(process.pid, signal.SIGKILL)
        output = process.communicate(timeout=3)
    # Even a exited group leader can leave descendants behind.
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except ProcessLookupError:
        return output
    for _ in range(10):
        try:
            os.killpg(process.pid, 0)
        except ProcessLookupError:
            return output
        time.sleep(0.05)
    raise Interrupted("Cannot confirm that the previous Claude process group has exited")


def native_call(args, prompt, output_schema, out, draft_path, seed):
    environment = connection_environment(args.effort)
    def scrub(text):
        for key in CONNECTION:
            value = environment.get(key)
            if value and (key in {"ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_CUSTOM_HEADERS"} or len(value) >= 8):
                text = text.replace(value, "[connection value redacted]")
        return text
    process = None
    started = time.monotonic()
    candidate = out / seed["candidate_directory"] if seed.get("candidate_directory") else None
    try:
        process = subprocess.Popen(command(args, output_schema, [out / "input"], candidate), cwd=out,
                                   stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                   text=True, encoding="utf-8", env=environment, shell=False, start_new_session=True)
        seed["pid"] = process.pid
        atomic_json(draft_path, seed)
        stdout, stderr = process.communicate(prompt, timeout=args.timeout_s)
        try:
            os.killpg(process.pid, 0)
        except ProcessLookupError:
            pass
        else:
            stop_process(process)
        draft = parse_stream(stdout, stderr, process.returncode)
    except subprocess.TimeoutExpired:
        stdout, stderr = stop_process(process)
        draft = parse_stream(stdout, stderr, process.returncode)
        draft["diagnostics"].append(f"Claude exceeded {args.timeout_s:g} seconds; process group reaped")
    except KeyboardInterrupt as exc:
        if process is not None:
            stdout, stderr = stop_process(process)
            seed.update(parse_stream(stdout, stderr, process.returncode))
        seed["diagnostics"] = ["Writing interrupted; process group reaped"]
        atomic_json(draft_path, strict_json(scrub(json.dumps(seed, ensure_ascii=False))))
        raise Interrupted("Writing interrupted") from exc
    except OSError as exc:
        draft = {"final_answer": None, "structured_output": None, "reads": [], "diagnostics": [scrub(str(exc))]}
    draft = strict_json(scrub(json.dumps(draft, ensure_ascii=False)))
    seed.update(draft)
    seed["state"] = "finished"
    seed["elapsed_s"] = round(time.monotonic() - started, 3)
    atomic_json(draft_path, seed)
    return seed


WRITE_SCHEMA = {"type": "object", "additionalProperties": False, "required": ["files", "notes", "missing"],
                "properties": {"files": {"type": "array", "items": {"type": "string"}, "uniqueItems": True},
                               "notes": {"type": "string"},
                               "missing": {"type": "array", "items": {"type": "string"}}}}


def candidate_name(name):
    path = PurePosixPath(name)
    return (len(path.parts) == 1 and name == path.name and "\\" not in name
            and path.suffix in {".yaml", ".yml"} and name != "dispatch.yml")


def candidate_files(directory):
    """Read only ordinary, direct, allowed candidate files after CLI exit."""
    if directory.is_symlink() or not directory.is_dir():
        raise Failure("write_failed", "Candidate directory was replaced", repairable=False)
    files, total = [], 0
    for path in sorted(directory.iterdir()):
        if not candidate_name(path.name) or path.is_symlink() or not path.is_file() or path.stat().st_nlink != 1:
            raise Failure("write_failed", f"Unexpected candidate entry: {path.name}", repairable=False)
        total += path.stat().st_size
        if total > MAX_INPUT_BYTES:
            raise Failure("write_failed", "Candidate exceeds 64 MiB; no file was truncated", repairable=False)
        files.append({"path": path.name, "content": path.read_bytes().decode("utf-8")})
    return files


def snapshot_hashes(directory):
    return {str(path.relative_to(directory)): sha(path.read_bytes()) for path in regular_files(directory)}


def schema_hashes(directory):
    from schema_template.tools import schema as template
    try:
        return {p.name: sha(p.read_bytes()) for p in template.directory_files(directory).values()}
    except (OSError, template.SchemaError) as exc:
        raise Failure("input_changed", f"Validated Schema files changed at {directory}: {exc}") from exc


def accept_files(files, out, contract=None, source_context=None):
    from schema_template.tools import schema as template
    if not files:
        raise Failure("write_failed", "Response did not include complete Schema files")
    names = set()
    for item in files:
        name = item["path"]
        if name in names or not candidate_name(name):
            raise Failure("write_failed", f"Expected distinct direct YAML nodes and dispatch.yaml; rejected {name!r}")
        names.add(name)
    if "dispatch.yaml" not in names or not {"root.yaml", "root.yml"} & names:
        raise Failure("write_failed", "Complete delivery requires root YAML and dispatch.yaml")
    target = out / "schema"
    if target.exists():
        shutil.rmtree(target)
    target.mkdir()
    for item in files:
        (target / item["path"]).write_text(item["content"], encoding="utf-8")
    if contract is not None:
        _, raw = template.read_directory(target)
        if not exact_value(raw["root"].value.get("CONTRACT"), contract):
            raise Failure("write_failed", "CONTRACT parsed values changed before normalization")
    plan = template.normalize_directory(target)
    offered = {item["path"]: sha(item["content"].encode("utf-8")) for item in files}
    if {plan.files[name].name: digest for name, digest in plan.source_hashes.items()} != offered:
        raise Failure("input_changed", "Candidate bytes differ from the collected delivery")
    for name, content in plan.candidates.items():
        path = plan.files[name]
        if sha(path.read_bytes()) != plan.source_hashes[name]:
            raise Failure("input_changed", "Candidate changed during normalization")
        path.write_text(content, encoding="utf-8")
    actual, documents = template.read_directory(target, include_dispatch=True)
    if contract is not None and not exact_value(documents["root"].value.get("CONTRACT"), contract):
        raise Failure("write_failed", "CONTRACT parsed values changed after normalization")
    expected = {name: doc.source_sha256 for name, doc in plan.documents.items()}
    if actual != plan.files or {name: doc.source_sha256 for name, doc in documents.items()} != expected:
        raise Failure("input_changed", "Candidate differs from its normalized snapshot")
    notices = [f"{item.severity}: {item.path}: {item.message}" for item in plan.corrections]
    origin = target if source_context is None else source_context
    resolved = template.validate_documents(actual, documents, notices=notices)
    template.validate_local_repositories({name: origin / file.name for name, file in actual.items()}, documents)
    if schema_hashes(target) != {path.name: expected[name] for name, path in actual.items()}:
        raise Failure("input_changed", "Candidate changed during final validation")
    return target, resolved, notices


def exact_value(left, right):
    if type(left) is not type(right):
        return False
    if isinstance(left, dict):
        return left.keys() == right.keys() and all(exact_value(left[key], right[key]) for key in left)
    if isinstance(left, (list, tuple)):
        return len(left) == len(right) and all(exact_value(a, b) for a, b in zip(left, right))
    return left == right


class Run:
    def __init__(self, args, mode):
        self.args, self.mode, self.out = args, mode, args.out
        self.result = {"status": "interrupted", "stop_reason": "interrupted", "calls_used": 0,
                       "schema": None, "notes": "notes.md"}
        if mode == "optimize":
            self.result.update(decision=None, required_fix=None)
        self.notes = []
        self.save()
        self.inputs = Inputs(self.out)
        self.inline_reads = []

    def save(self):
        (self.out / "notes.md").write_text("\n\n".join(self.notes) + "\n", encoding="utf-8")
        atomic_json(self.out / "result.json", self.result)

    def finish(self, status, reason, note=None, **values):
        if note:
            self.notes.append(str(note))
        self.result.update(status=status, stop_reason=reason, **values)
        self.save()
        return {"complete": 0, "incomplete": 1, "interrupted": 2}[status]

    def preparation(self):
        task = self.inputs.file(self.args.task, self.inputs.root / "task" / self.args.task.name)
        self.inputs.closure(self.args.task)
        task_materials = [self.out / item["snapshot"] for item in self.inputs.records.values()]
        docs = [self.inputs.file(CHECKOUT / "schema_docs" / name, self.inputs.root / "schema_docs" / name)
                for name in DOC_NAMES]
        method = self.inputs.file(CHECKOUT / f"{self.mode.upper()}_SCHEMA.md", self.inputs.root / f"{self.mode.upper()}_SCHEMA.md")
        template_files = [self.inputs.file(CHECKOUT / "schema_template" / name,
                                          self.inputs.root / "schema_template" / name) for name in ("README.md", "starter.yaml", "dispatch.yaml")]
        # A small, complete existing format example; never the target Task's answer.
        example = CHECKOUT / "schema_template" / "examples" / "qsa_prefill"
        example_files = [self.inputs.file(example / name,
                        self.inputs.root / "schema_template" / "examples" / example.name / name)
                        for name in ("README.md", "root.yaml", "dispatch.yaml")]
        prompt_file = CHECKOUT / f"schema_{self.mode}" / "prompt" / f"{self.mode}.md"
        prompt = self.inputs.file(prompt_file, self.inputs.root / "instructions.md")
        self.inline_reads = [str(path) for path in (docs[0], method, prompt, *task_materials)]
        self.inline_reads.append(str(template_files[-1]))
        text = self.inputs.text([prompt, docs[0], method, *task_materials, template_files[-1]])
        text += "\nREADABLE DOC1–6 and Template (in every call, including repair, read relevant sections via Read or Grep with numbered content output):\n"
        text += "\n".join(map(str, [*docs[1:], *template_files]))
        text += "\nOPTIONAL complete Template format example (format reference only; not evidence for the current Task, device, or stack):\n"
        text += "\n".join(map(str, example_files))
        text += f"\nInput manifest (original paths, fixed bytes, verified Git facts, bindings): {self.inputs.root / 'manifest.json'}\n"
        text += ("Use Read/Glob/Grep only on this input snapshot and the current candidate directory; do not search the original checkout or .git. "
                 "Original paths are locator context only: resolve any relative link against its original file, then read its matching snapshot in manifest.json (unlisted targets are not supplied).\n")
        return text

    def repair_prompt(self, error):
        path = self.out / "drafts" / f"{self.result['calls_used']:02d}.json"
        draft = strict_json(path.read_bytes())
        draft.setdefault("host_diagnostics", []).append(str(error))
        atomic_json(path, draft)
        return ("\nHOST DIAGNOSTIC: " + str(error) +
                "\nPREVIOUS FINAL RESPONSE (may be null):\n" + json.dumps(draft.get("structured_output"), ensure_ascii=False) +
                "\nRETRY INSTRUCTIONS: Previous candidate files, if any, have been copied into this call's candidate directory. "
                "Resolve the diagnostic above and re-read the relevant DOC1–6 sections in this call. "
                "If revising, inspect and fix the copied files there and list the complete delivered Schema in files[]; "
                "otherwise leave files=[]. In all cases, return decision, required_fix, notes, and missing[].")

    def call(self, prompt, output_schema, phase):
        if self.result["calls_used"] >= self.args.max_calls:
            raise Failure("write_failed", "The finite writing call allowance was exhausted")
        if len(prompt.encode()) > MAX_PROMPT_BYTES:
            raise Failure("needs_input", "Request exceeds 16 MiB; no input was truncated")
        self.result["calls_used"] += 1
        self.save()  # Count selection, malformed responses, timeouts, and failures before launch.
        drafts = self.out / "drafts"
        drafts.mkdir(exist_ok=True)
        draft_path = drafts / f"{self.result['calls_used']:02d}.json"
        seed = {"phase": phase, "state": "starting", "pid": None, "inline_reads": self.inline_reads}
        candidate = None
        self.last_candidate_written = False
        if phase != "select":
            candidate = drafts / f"{self.result['calls_used']:02d}"
            candidate.mkdir()
            seed["candidate_directory"] = str(candidate.relative_to(self.out))
            if phase in {"repair", "repair_write"} and self.result["calls_used"] > 1:
                previous = drafts / f"{self.result['calls_used'] - 1:02d}"
                if previous.is_dir():
                    for item in candidate_files(previous):
                        (candidate / item["path"]).write_text(item["content"], encoding="utf-8")
            prompt += (f"\nCANDIDATE DIRECTORY (the only writable location): {candidate}\n"
                       "Only when choosing revise, write the complete Schema (dispatch.yaml and direct .yaml/.yml design node files with meaningful names) here. "
                       "Use Write/Edit incrementally as decisions become concrete rather than waiting for the final JSON response. "
                       "In the final JSON, return only the delivered filenames (never YAML content) in files[] for revise, or files=[] for keep, repair, or blocking missing[]. "
                       "Partial work and files omitted from files[] are preserved as drafts, not accepted deliveries.\n")
        atomic_json(draft_path, seed)
        print(f"{self.mode}: {phase} call {self.result['calls_used']}/{self.args.max_calls}", file=sys.stderr)
        before = snapshot_hashes(self.inputs.root)
        candidate_before = snapshot_hashes(candidate) if candidate else {}
        draft = native_call(self.args, prompt, output_schema, self.out, draft_path, seed)
        if snapshot_hashes(self.inputs.root) != before:
            raise Failure("input_changed", "Writer changed fixed input bytes")
        for record in draft.get("writes", []):
            written = record.get("input", {}).get("file_path")
            if record.get("status") != "completed":
                continue
            written = (self.out / written).resolve() if isinstance(written, str) else None
            if candidate is None or written is None or written.parent != candidate or not candidate_name(written.name):
                raise Failure("write_failed", "Native writer modified a file outside its candidate scope", repairable=False)
        files = candidate_files(candidate) if candidate else []
        self.last_candidate_written = bool(files)
        draft["candidate_files"] = [{"path": item["path"], "bytes": len(item["content"].encode()),
                                     "sha256": sha(item["content"].encode())} for item in files]
        atomic_json(draft_path, draft)
        if draft.get("diagnostics"):
            repairable = bool(draft.get("structured_output") or
                              (candidate and snapshot_hashes(candidate) != candidate_before))
            detail = "; ".join(draft["diagnostics"])
            if not repairable:
                detail += "; no new candidate content or final decision was produced, so an identical automatic repair is not useful"
            raise Failure("write_failed", detail, repairable=repairable)
        from jsonschema import Draft202012Validator
        errors = list(Draft202012Validator(output_schema).iter_errors(draft.get("structured_output")))
        if errors:
            # Do not put an enormous/possibly sensitive rejected instance in diagnostics.
            raise Failure("write_failed", "Malformed response at " + ", ".join("/".join(map(str, error.path)) or "root"
                                                                                 for error in errors[:8]), repairable=bool(files or draft.get("structured_output")))
        self.last_reads = draft.get("reads", [])
        if phase != "select":
            docs = {self.inputs.root / "schema_docs" / name for name in DOC_NAMES[1:]}
            if not has_doc_read(self.last_reads, self.out, docs):
                raise Failure("write_failed", "Writer must read relevant DOC1–6 content in this call "
                              "(completed Read or Grep with numbered content matches)")
        answer = deepcopy(draft["structured_output"])
        if candidate is not None:
            delivered = answer["files"]
            available = {item["path"]: item for item in files}
            if any(name not in available for name in delivered):
                raise Failure("write_failed", "Final response names an absent or unauthorized candidate file")
            answer["files"] = [available[name] for name in delivered]
        return answer


def parser(mode):
    result = argparse.ArgumentParser(description=f"Standalone Schema {mode}; scoped candidate writing, host-validated outputs")
    result.add_argument("--task", required=True, type=Path)
    result.add_argument("--out", required=True, type=Path)
    result.add_argument("--model", default=DEFAULT_MODEL)
    result.add_argument("--effort", choices=("low", "medium", "high", "xhigh", "max"), default="max")
    result.add_argument("--max-calls", type=int, default=3 if mode == "design" else 2)
    result.add_argument("--timeout-s", type=float, default=3600)
    result.add_argument("--reference", action="append", default=[], type=Path,
                        help="supplementary file or complete directory (repeatable)")
    if mode != "design":
        result.add_argument("--schema", required=True, type=Path)
        result.add_argument("--kernel", type=Path)
        result.add_argument("--feedback", action="append", required=True, type=Path)
    return result


def cli(mode, execute, argv=None):
    arguments = parser(mode)
    args = arguments.parse_args(argv)
    if args.max_calls <= 0 or args.timeout_s <= 0 or not args.timeout_s < float("inf"):
        arguments.error("--max-calls and --timeout-s must be positive finite values")
    if not args.model.strip():
        arguments.error("--model cannot be empty")
    try:
        for key in ("task", "schema", "kernel"):
            if hasattr(args, key) and getattr(args, key) is not None:
                setattr(args, key, input_path(getattr(args, key)))
        if not args.task.is_file():
            raise Failure("needs_input", "--task must be a file")
        for key in ("feedback", "reference"):
            if hasattr(args, key):
                setattr(args, key, [input_path(path) for path in getattr(args, key)])
        args.out = no_links(args.out.expanduser())
        if args.out.exists():
            raise Failure("needs_input", "--out must be a new directory")
        sources = [args.task, *getattr(args, "feedback", []), *getattr(args, "reference", [])]
        for key in ("schema", "kernel"):
            if getattr(args, key, None):
                item = getattr(args, key)
                sources.append(item.parent if key == "schema" and item.is_file() else item)
        if any(args.out == path or args.out in path.parents or (path.is_dir() and path in args.out.parents)
               for path in sources):
            raise Failure("needs_input", "--out cannot contain or overlap an input")
        protected = [CHECKOUT / name for name in PROTECTED]
        if os.environ.get("CLAUDE_CONFIG_DIR"):
            protected.append(Path(os.environ["CLAUDE_CONFIG_DIR"]).expanduser().resolve())
        protected += [Path.home() / name for name in (".claude", ".codex", ".ssh", ".aws")]
        if any(args.out == path or path in args.out.parents or args.out in path.parents for path in protected):
            raise Failure("needs_input", "--out overlaps a protected source directory")
        args.out.mkdir(parents=True)
    except (Failure, OSError) as exc:
        arguments.error(str(exc))
    run = Run(args, mode)
    previous = signal.getsignal(signal.SIGTERM)
    signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(KeyboardInterrupt()))
    try:
        code = execute(run)
    except (KeyboardInterrupt, Interrupted) as exc:
        code = run.finish("interrupted", "interrupted", str(exc) or "Writing interrupted")
    except Failure as exc:
        code = run.finish("incomplete", exc.reason, str(exc))
    except Exception as exc:
        # File/schema diagnostics are useful; no environment or stream dumps are attached.
        code = run.finish("incomplete", "write_failed", f"{type(exc).__name__}: {exc}")
    finally:
        signal.signal(signal.SIGTERM, previous)
    print(run.out / "result.json")
    return code


OPTIMIZE_SCHEMA = deepcopy(WRITE_SCHEMA)
OPTIMIZE_SCHEMA["required"] += ["decision", "required_fix"]
OPTIMIZE_SCHEMA["properties"].update(
    decision={"enum": ["keep", "repair", "revise", None]}, required_fix={"type": ["boolean", "null"]})


def files_digest(files):
    return sha(json.dumps(files, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode())


def tree_hashes(path):
    if path.is_file():
        return {path.name: sha(path.read_bytes())}
    return {str(item.relative_to(path)): sha(item.read_bytes()) for item in regular_files(path)}


def require_complete_kernel(path):
    if path is None or path.is_dir():
        return
    content = path.read_text(encoding="utf-8")
    if not content.strip():
        raise Failure("needs_input", "An empty file is not a kernel; supply complete source or a real design_gap result")
    if path.suffix == ".py":
        import ast
        try:
            tree = ast.parse(content)
        except SyntaxError:
            return  # Broken source is legitimate optimization evidence.
        for node in ast.walk(tree):
            modules = []
            if isinstance(node, ast.ImportFrom):
                if node.level:
                    raise Failure("needs_input", "Kernel has relative imports; pass its complete source directory")
                modules = [node.module] if node.module else []
            elif isinstance(node, ast.Import):
                modules = [item.name for item in node.names]
            for module in modules:
                local = path.parent / module.split(".")[0]
                if local.with_suffix(".py").is_file() or local.is_dir():
                    raise Failure("needs_input", f"Kernel imports local {module}; pass its complete source directory")
    elif re.search(r'^\s*#\s*include\s*"', content, re.MULTILINE):
        raise Failure("needs_input", "Kernel has local includes; pass its complete source directory")


def read_feedback(run):
    """Identify the supplied feedback and its current diagnosis before fixing other links."""
    objects = {}

    def read_object(path):
        if not path.is_file() or path.suffix != ".json" or path in objects:
            return
        fixed = run.inputs.file(path)
        try:
            value = strict_json(fixed.read_bytes())
        except ValueError:
            return
        if isinstance(value, dict):
            objects[path] = value

    entries = []
    for supplied in run.args.feedback:
        path = input_path(supplied)
        if path.is_dir():
            path = next((path / name for name in ("result.json", "feedback.json")
                         if (path / name).is_file()), path)
        entries.append(path)
        read_object(path)
        value = objects.get(path, {})
        if "stop_reason" in value and isinstance(value.get("feedback"), str):
            read_object(input_path(path.parent / value["feedback"]))
    ordinary = collect_references(run, objects)
    closures = {}
    sources = entries if ordinary else run.args.feedback
    for source in sources:
        seen = set()
        run.inputs.closure(source, seen, feedback_entries=objects, ordinary=ordinary)
        closures[str(source)] = sorted(map(str, seen))
    run.inputs.bindings["feedback_files"] = [str(path) for path in objects]
    run.inputs.bindings["feedback_closures"] = closures
    run.inputs.save()
    return list(objects.items())


def collect_references(run, feedback):
    if not run.args.reference and all(value.get("materials", []) == [] for value in feedback.values()):
        return set()
    from schema_implement.tools import coder
    from schema_workflow.workflow import schema_reference_directory, Problem as ClassificationError

    inputs = run.inputs
    captured = {}
    aliases = {}

    def identity(name, fingerprint):
        key = (name, fingerprint)
        while key in aliases:
            key = aliases[key]
        return key

    requests = []
    try:
        for path in dict.fromkeys(run.args.reference):
            requests.append((path, None, None))
        for owner, value in feedback.items():
            for path, entry in coder.declared_materials(owner, value):
                requests.append((path, owner, entry))
        for path, owner, entry in requests:
            try:
                source = input_path(path)
                if schema_reference_directory(source):
                    raise Failure("needs_input", f"Schema neighbors are only used by Task → Design: {source}")
                coder.check_snapshot_path(source, run.out)
                if source.is_relative_to(run.out):
                    raise Failure("needs_input", f"Material overlaps the output: {source}")
                if source not in captured:
                    label = f"reference/{len(captured):03d}"
                    copied = inputs.tree(source, label)
                    root = copied.parent if source.is_file() else copied
                    files = tree_hashes(root)
                    coder.validate_reference(source, root, files)
                    captured[source] = (root, files, files_digest(files))
                root, files, fingerprint = captured[source]
                if entry is not None:
                    coder.verify_material(owner, entry, files)
            except (Failure, coder.Problem, ClassificationError) as exc:
                if owner is None:
                    raise
                reason = exc.kind if isinstance(exc, coder.Problem) else exc.reason
                raise Failure(reason, f"{owner} material {path}: {exc}") from exc

            if entry and isinstance(entry.get("origin"), str):
                received = identity(str(source), fingerprint)
                original = identity(entry["origin"], fingerprint)
                if received != original:
                    aliases[received] = original
    except (coder.Problem, ClassificationError) as exc:
        raise Failure("needs_input" if isinstance(exc, ClassificationError) else exc.kind, str(exc)) from exc

    # A later declaration can connect two independently supplied, already verified roots.
    # Publish the groups only after all aliases and their byte identities are known.
    packages = {}
    for source, (root, files, fingerprint) in captured.items():
        key = identity(str(source), fingerprint)
        if key not in packages:
            packages[key] = {"snapshot": str(root.relative_to(run.out)), "origin": key[0], "sources": [],
                             "files": files, "sha256": fingerprint}
        else:
            canonical = Path(packages[key]["snapshot"])
            for name in files:
                member = source if source.is_file() else source / name
                inputs.records[str(member)]["snapshot"] = str(canonical / name)
            shutil.rmtree(root)
        packages[key]["sources"].append(str(source))
    inputs.bindings["references"] = list(packages.values())
    inputs.save()
    seen = set(captured)
    for source, (_, files, _) in captured.items():
        if source.is_dir():
            seen.update(source / name for name in files)
    return seen


def feedback_evidence(objects, schema_source, resolved, kernel_source):
    schema_hashes = tree_hashes(schema_source)
    kernel_hashes = tree_hashes(kernel_source) if kernel_source else None
    for origin, value in objects:
        for key, expected in (("schema", schema_hashes), ("kernel", kernel_hashes)):
            binding = value.get(key)
            if not isinstance(binding, dict) or expected is None:
                continue
            stated = binding.get("files")
            if stated is not None and stated != expected:
                raise Failure("needs_input", f"Feedback {key} files do not match the supplied material: {origin}")
            if binding.get("sha256") is not None and binding["sha256"] != files_digest(expected):
                raise Failure("needs_input", f"Feedback {key} digest does not match the supplied material: {origin}")
            if key == "schema" and binding.get("effective_identity") is not None:
                actual = {name: resolved.effective_identity(name) for name in resolved.source_files}
                if binding["effective_identity"] != actual:
                    raise Failure("needs_input", f"Feedback Schema source identity does not match: {origin}")
    if kernel_source is None:
        valid = False
        by_path = {str(path): value for path, value in objects}
        for origin, value in objects:
            if value.get("stop_reason") != "design_gap" or value.get("kernel", "absent") is not None:
                continue
            link = value.get("feedback")
            if not isinstance(link, str):
                continue
            feedback_path = (origin.parent / link).resolve()
            diagnosis = by_path.get(str(feedback_path), {}).get("diagnosis", {})
            if diagnosis.get("kind") == "design_gap" and isinstance(diagnosis.get("detail"), str) and diagnosis["detail"].strip():
                valid = True
        if not valid:
            raise Failure("needs_input", "Without --kernel, feedback must include an Implement design_gap result with no kernel and its concrete diagnosis")


def substantively_changed(original, revised):
    def content(resolved):
        result = {}
        for name in resolved.source_files:
            node = resolved.effective_document(name)
            meta = node["META_DATA"]
            result[name] = {"DESIGN": node["DESIGN"], "REALIZATION": node.get("REALIZATION"),
                            "Dispatch": {key: value for key, value in meta.get("Dispatch", {}).items() if key != "id"}}
        return result
    return not exact_value(content(original), content(revised))


def check_task_identity(original, revised):
    for name, node in revised.raw_task.items():
        old = original.raw_task.get(name, original.raw_task["root"])
        for field in ("Name", "Describe"):
            if not exact_value(old["META_DATA"].get(field), node["META_DATA"].get(field)):
                raise Failure("write_failed", f"Task identity changed at {name}.META_DATA.{field}")
        if name in original.raw_task:
            for field in set(old["META_DATA"]) | set(node["META_DATA"]):
                if field not in {"Version", "Dispatch"} and not exact_value(old["META_DATA"].get(field), node["META_DATA"].get(field)):
                    raise Failure("write_failed", f"Optimization changed fixed metadata at {name}.META_DATA.{field}")
            allowed = {"DESIGN", "REALIZATION", "META_DATA", "CONTRACT"}
            if any(not exact_value(old.get(key), node.get(key)) for key in set(old) | set(node) if key not in allowed):
                raise Failure("write_failed", f"Optimization changed fields outside Design/Realization at {name}")


def execute(run):
    prompt = run.preparation()
    source = run.args.schema if run.args.schema.is_dir() else run.args.schema.parent
    inlined_sources = {source for source, record in run.inputs.records.items()
                       if str(run.out / record["snapshot"]) in run.inline_reads}
    feedback = read_feedback(run)
    try:
        directory, original, notices = run.inputs.schema(run.args.schema, "schema")
    except Failure:
        raise
    except Exception as exc:
        raise Failure("needs_input", f"The existing Schema is not a complete valid input: {exc}") from exc
    run.notes.extend(notices)
    require_complete_kernel(run.args.kernel)
    kernel = run.inputs.tree(run.args.kernel, "kernel") if run.args.kernel else None
    feedback_evidence(feedback, directory, original, kernel)
    paths = [directory / file.name for file in original.source_files.values()] + [directory / "dispatch.yaml"]
    if kernel:
        paths += regular_files(kernel) if kernel.is_dir() else [kernel]
    excluded = {str(path) for path in paths} | set(run.inline_reads)
    excluded.update(str(run.inputs.root / "docs" / name) for name in DOC_NAMES)
    for record in run.inputs.records.values():
        path = run.out / record["snapshot"]
        if record["source"] in inlined_sources or path.is_relative_to(directory):
            continue  # Schema attachments are preserved for keep; only index and node text are authoring inputs.
        if path.is_relative_to(run.inputs.root / "reference"):
            try:
                path.read_bytes().decode("utf-8")
            except UnicodeDecodeError:
                continue  # The binary member remains accessible in its verified package.
        if str(path) not in excluded and path.suffix not in {".png", ".jpg", ".jpeg", ".pdf", ".zip", ".gz", ".tar", ".whl"}:
            paths.append(path)
            excluded.add(str(path))
    run.inline_reads.extend(map(str, paths))
    prompt += run.inputs.text(paths)
    prompt += "\nFULL EFFECTIVE SCHEMA / FROM CHAINS / ALL SHARED USERS:\n" + json.dumps(run.inputs.bindings["schema"], ensure_ascii=False)
    prompt += "\nDECISION: Return one evidence-backed decision (keep, repair, or revise) with an explicit boolean required_fix and nonempty notes—or, if missing evidence blocks a trustworthy decision, list the gaps in missing[] with decision=null and required_fix=null."
    if kernel is None:
        prompt += "\nThere is no kernel: this is a real Implement design_gap. Analyze that diagnosis; do not invent code or measurements."
    contract = original.raw_task["root"]["CONTRACT"]
    diagnostic = ""
    failed_revision = False
    while run.result["calls_used"] < run.args.max_calls:
        try:
            answer = run.call(prompt + diagnostic, OPTIMIZE_SCHEMA, "optimize" if not diagnostic else "repair_write")
            if answer["missing"]:
                return run.finish("incomplete", "needs_input", answer["notes"] + "\nMissing:\n" + "\n".join(answer["missing"]), decision=None)
            decision, required = answer["decision"], answer["required_fix"]
            if failed_revision and decision == "keep":
                raise Failure("write_failed", "A failed revision cannot be hidden by returning keep")
            if decision not in {"keep", "repair", "revise"} or type(required) is not bool or not answer["notes"].strip():
                raise Failure("write_failed", "A decision requires nonempty evidence notes and an explicit required_fix boolean")
            if decision == "keep" and required:
                raise Failure("write_failed", "keep must have required_fix=false")
            if decision == "repair" and not required:
                raise Failure("write_failed", "repair must have required_fix=true")
            if required and answer["notes"].strip():
                run.result["required_fix"] = True
            if decision in {"keep", "repair"}:
                if answer["files"]:
                    raise Failure("write_failed", "keep/repair must leave the input Schema unchanged and contain no files")
                return run.finish("complete", "done", answer["notes"], schema=str(directory.relative_to(run.out)), decision=decision, required_fix=required)
            failed_revision = True
            target, revised, notices = accept_files(answer["files"], run.out, contract, source_context=source)
            check_task_identity(original, revised)
            if not substantively_changed(original, revised):
                raise Failure("write_failed", "revise has no substantive parsed Design/Realization/routing change")
            run.notes.extend(notices)
            return run.finish("complete", "done", answer["notes"], schema=str(target.relative_to(run.out)), decision="revise", required_fix=required)
        except Interrupted:
            raise
        except Exception as exc:
            if isinstance(exc, Failure) and (exc.reason in {"needs_input", "input_changed"} or not exc.repairable):
                raise
            failed_revision = failed_revision or run.last_candidate_written
            diagnostic = run.repair_prompt(exc) + "\nIf a previous revision failed or wrote candidate files, do not relabel it as keep."
            run.notes.append(str(exc))
    return run.finish("incomplete", "write_failed", "No valid optimization decision was received within the call allowance", decision=None)


def main(argv=None):
    return cli("optimize", execute, argv)
