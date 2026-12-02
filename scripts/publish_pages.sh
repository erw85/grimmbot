#!/usr/bin/env bash
# Copy the browser version of GrimmBot (static/) to the gh-pages branch, which GitHub Pages
# serves at https://<owner>.github.io/grimmbot/. Run from the repository after changing
# static/ (and after `python scripts/build_static.py` if space/ changed):
#     bash scripts/publish_pages.sh
# Then: git push origin gh-pages
set -euo pipefail
ROOT=$(git rev-parse --show-toplevel)
SRC_COMMIT=$(git -C "$ROOT" rev-parse --short HEAD)
WORK=$(mktemp -d)
trap 'git -C "$ROOT" worktree remove --force "$WORK" >/dev/null 2>&1 || true' EXIT

if git -C "$ROOT" rev-parse --verify --quiet gh-pages >/dev/null; then
  git -C "$ROOT" worktree add --quiet "$WORK" gh-pages
elif git -C "$ROOT" ls-remote --exit-code --heads origin gh-pages >/dev/null; then
  git -C "$ROOT" fetch --quiet origin gh-pages
  git -C "$ROOT" worktree add --quiet -b gh-pages "$WORK" FETCH_HEAD
else
  git -C "$ROOT" worktree add --quiet --detach "$WORK"
  git -C "$WORK" checkout --quiet --orphan gh-pages
  git -C "$WORK" rm -rf --quiet .
fi

find "$WORK" -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
cp "$ROOT"/static/index.html "$ROOT"/static/grimm.js "$ROOT"/static/grimm_data.js "$WORK"/
touch "$WORK/.nojekyll"     # serve the files as they are
cat > "$WORK/README.md" <<'EOF'
# GrimmBot (website)

This branch is the website GitHub Pages serves. It is generated from `static/` on the
development branch by `scripts/publish_pages.sh`: do not edit it by hand.
EOF

git -C "$WORK" add -A
if git -C "$WORK" diff --cached --quiet; then
  echo "gh-pages is already up to date."
else
  git -C "$WORK" commit --quiet -m "Website from $SRC_COMMIT (static/)"
  echo "gh-pages updated from $SRC_COMMIT. Now run: git push origin gh-pages"
fi
