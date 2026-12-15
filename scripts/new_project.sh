#!/usr/bin/env bash
# Start a new project site under projects/ from the blank template pages.
#
# Usage, from the repository root:
#   scripts/new_project.sh <slug> "Project Name"
#
# <slug> becomes the folder name and the URL path (letters, digits, dashes).
set -euo pipefail

if [[ $# -lt 2 ]]; then
  echo "usage: $0 <slug> \"Project Name\"" >&2
  exit 1
fi

slug="$1"
name="$2"
root="$(cd "$(dirname "$0")/.." && pwd)"
dest="$root/projects/$slug"

if [[ ! "$slug" =~ ^[a-z0-9-]+$ ]]; then
  echo "slug must be lowercase letters, digits, and dashes" >&2
  exit 1
fi
if [[ -e "$dest" ]]; then
  echo "$dest already exists" >&2
  exit 1
fi

mkdir -p "$dest"
cp -R "$root/docs" "$dest/docs"
rm -f "$dest/docs/education.md" "$dest/docs/tech-transitions.md"

cat > "$dest/mkdocs.yml" <<YML
# $name project site. Everything not listed here is inherited from the
# template's mkdocs.yml at the repository root.
#
# Preview from the repository root with:
#   uv run mkdocs serve -f projects/$slug/mkdocs.yml
INHERIT: ../../mkdocs.yml

site_name: $name
site_description: One-sentence description of the project, used by search engines and the landing page.
site_url: https://mit-ai-accelerator.github.io/project-website-template/$slug/

nav:
  - Home: index.md
  - Team: team.md
  - Data: data.md
  - Publications: publications.md
YML

sed -i.bak "s/Project Name/$name/" "$dest/docs/index.md" && rm -f "$dest/docs/index.md.bak"

echo "Created projects/$slug. Next:"
echo "  1. Edit projects/$slug/mkdocs.yml (site_description, nav)"
echo "  2. Replace the placeholder text in projects/$slug/docs/*.md"
echo "  3. uv run mkdocs serve -f projects/$slug/mkdocs.yml"
