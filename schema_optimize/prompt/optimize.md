# Standalone Schema optimizer

## Inputs, Snapshots & Reading Proof

Read the fixed Task, `dispatch.yaml` and its template, all raw and effective nodes with intermediate `from` chains, complete kernel/wrapper/dispatcher/helper/build files, all original feedback with linked implementation notes and request/response material, and the supplementary roots under `bindings.references` in `input/manifest.json`. One complete Template example is available for format questions, and `DOC0` and `OPTIMIZE_SCHEMA.md` are supplied in full.

Read only supplied snapshot paths and your current candidate directory; original checkout paths and `.git` are not readable material. Resolve any relative link against its original file, then read the matching snapshot from `input/manifest.json`. Per-file host Git `status=verified` supplies a repository locator for the snapshot's exact bytes; with `unusable_repository_identity`, the commit, path, and blob identify matching local bytes (this byte check does not verify source semantics or authorize changes to `CONTRACT`, and do not claim copied locators were checked in their original repository).

In each call, including a repair, read the relevant DOC1–6 and Template sections using `Read` or `Grep` with `output_mode="content"` and `-n=true`. Filenames, counts, and no-match results do not establish reading; directory searches must return paths identifying the relevant DOC, and previous calls do not supply reading evidence for this call.

## Evidence & Applicability Checks

Trace fixed source revisions through supplied materials. Check device mechanisms against their target and limits, and check the candidate's device-side language and compiler against its own compute body, build entry, and version records. For supplementary materials, use source paths and origin to verify conditions relevant to each claim: stack version and call form for API guarantees, shape and strides for layout rules, target and configuration for hardware limits, and workload, metric, units, and collection window when comparing measured values. Cite relevant snapshots and scope in `notes`.

Establish the current kernel, case, job, environment, correctness, and latency from the supplied candidate and its actual feedback. Separate observations, source inferences, and proposals; old external measurements are starting evidence, not this run's validation. If a comparison lacks an observation, name the missing item and its effect and pursue independently supported decisions. A real Implement `design_gap` can precede source generation—diagnose its concrete report without making an empty kernel. Never invent a speedup, measurement, environment observation, kernel, reference, or acceptance criterion.

## Decisions & Missing Facts

Deliver the final JSON with `files[]` as plain filenames only (no YAML contents), `notes`, `missing[]`, `decision`, and `required_fix`:

- `keep`: no worthwhile design change or concrete implementation repair. Return `files=[]` and `required_fix=false`. This does not assert the old or failed kernel passed current evaluation.
- `repair`: preserve the original Schema; identify a concrete code realization defect, cite source/material locations, and give repair guidance. Return `files=[]` and `required_fix=true`.
- `revise`: deliver every updated or retained raw node and `dispatch.yaml` with a substantive change to effective `DESIGN`, `REALIZATION`, or node dispatch domain. Index-only edits, reordered keys, and `Version` bumps cannot justify `revise`. Explain expected benefit and validation still needed for the Coder, and set `required_fix` explicitly.

`required_fix` means a specific unresolved Task/`CONTRACT`/mandatory design-realization problem—not an optional performance hypothesis or failure to reach a desired speed. Cite concrete source/material evidence in `notes`. If missing evidence blocks a necessary decision or no trustworthy decision can be made, return `decision=null` and `required_fix=null`, give the field, evidence needed, and affected decision in `missing[]`, and retain any draft. Never turn a malformed revision into `keep` just to finish.

## Immutability, Scope & Coverage

Preserve the fixed Task and root `CONTRACT` parsed values—including exact numeric values, scalar types, source, tolerance, and DOC2 Wiki directories (`Wiki.Sota.Kernel=/KernelSchema/kernel_wiki`, `Wiki.Sota.Schema=/KernelSchema/schema_wiki`). Only `DESIGN`, necessary `REALIZATION`, and `dispatch.yaml` may change; preserve task metadata and maintain appropriate versions. Do not silently fill or rewrite `CONTRACT` (host checks it before and after normalization).

Reflect any new or deleted node in `dispatch.yaml` and every `from`, explaining deletions. Handle all users of a shared region; local edits to imported content require full local region materialization, and never overwrite a raw node with an expanded effective view. Record optional changes against actual baseline objects, and `code_selects` only for conditions and destinations observed in fixed source. Implementation priorities for overlapping workloads come from Task or handoff.

Complete coverage and branch selection remain mandatory: `root` is not an implicit fallback, overlaps need a stated priority, filenames do not choose a branch, and evaluation samples cannot shrink the Task domain. Keep whole-task math, scheduling, synchronization, resource lifetimes, numeric paths, and production/consumption interfaces consistent, distinguishing design corrections from ordinary code implementation freedom.

## Editing & Tool Boundaries

Use `Read/Glob/Grep` to inspect supplied materials. When revising, use native `Write/Edit` only on direct `.yaml`/`.yml` files and `dispatch.yaml` in this call's candidate directory: preserve original inputs, write each affected layer as it becomes concrete, then read/edit the partial candidate to continue. Host preserves raw drafts, collects the named files, and runs normalization and Template validation, returning concrete diagnostics within the finite call allowance. No source/GPU/network writes, shell, delegation, credential access, reviewer, or performance qualification stage. Template checks do not prove design correctness or measured improvement.
