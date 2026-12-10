#!/bin/bash
# Run under unshare -Urnm. Arguments are the exported chroot and a probe with its arguments.
set -eu
jail=$1
shift
mount --make-rprivate /
mkdir -p "$jail"/{usr,tmp,etc,dev,audit/cmark,audit/yaml}
chmod 1777 "$jail/tmp"
mkdir -p "$jail/tmp/reader"
printf "%s\n" "reader:x:0:0:Offline reader:/tmp/reader:/bin/sh" > "$jail/etc/passwd"
cp /etc/ld.so.cache "$jail/etc/ld.so.cache"
for path in bin lib lib64; do ln -sfn "usr/$path" "$jail/$path"; done
mount --bind /usr "$jail/usr"
mount -o remount,bind,ro "$jail/usr"
for path in null urandom; do
  touch "$jail/dev/$path"
  mount --bind "/dev/$path" "$jail/dev/$path"
done
mount --bind /tmp/gpu-wiki-r06-cmarkgfm "$jail/audit/cmark"
mount -o remount,bind,ro "$jail/audit/cmark"
mount --bind /tmp/ks-b01-k1-python-deps "$jail/audit/yaml"
mount -o remount,bind,ro "$jail/audit/yaml"
exec chroot "$jail" /usr/bin/env -i LANG=C.UTF-8 PYTHONIOENCODING=utf-8 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/audit/yaml GIT_OPTIONAL_LOCKS=0 GIT_TERMINAL_PROMPT=0 GIT_ALLOW_PROTOCOL= GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null PATH=/usr/local/python/3.13.12/bin:/usr/local/cuda-13.1/bin:/usr/bin:/bin "$@"
