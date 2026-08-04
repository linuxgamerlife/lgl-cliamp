#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
    echo "Usage: $0 OUTDIR" >&2
    exit 2
fi

outdir=$(realpath -m "$1")
repo_root=$(git -C "$(dirname "$0")" rev-parse --show-toplevel)
spec_path="$repo_root/lgl/lgl-cliamp.spec"
version=$(awk '/^Version:/ { print $2; exit }' "$spec_path")

if [[ -z "$version" ]]; then
    echo "Unable to read Version from $spec_path" >&2
    exit 1
fi

workdir=$(mktemp -d)
cleanup() {
    chmod -R u+w "$workdir" 2>/dev/null || true
    rm -rf "$workdir"
}
trap cleanup EXIT

source_name="lgl-cliamp-$version"
source_dir="$workdir/$source_name"
mkdir -p "$outdir" "$source_dir"

git -C "$repo_root" ls-files --cached --others --exclude-standard -z \
    | tar -C "$repo_root" --null -T - -cf - \
    | tar -xf - -C "$source_dir"

export GOPATH="$workdir/gopath"
export GOMODCACHE="$workdir/gomodcache"
export GOCACHE="$workdir/gocache"

(
    cd "$source_dir"
    go mod vendor
)

tar --sort=name \
    --mtime="@$(git -C "$repo_root" log -1 --format=%ct)" \
    --owner=0 --group=0 --numeric-owner \
    -C "$workdir" -czf "$workdir/$source_name.tar.gz" "$source_name"

rpmbuild -bs "$source_dir/lgl/lgl-cliamp.spec" \
    --define "_sourcedir $workdir" \
    --define "_srcrpmdir $outdir"
