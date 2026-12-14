# Project website template

A template for DAF-MIT AI Accelerator project websites, modelled on
[betternetworks.mit.edu](https://betternetworks.mit.edu/). It is a
[MkDocs](https://www.mkdocs.org/) site using the
[Material](https://squidfunk.github.io/mkdocs-material/) theme: pages are plain
Markdown files in `docs/`.

## Requirements

Only [uv](https://docs.astral.sh/uv/getting-started/installation/). It installs
the pinned versions from `uv.lock` into a local `.venv/` the first time you run
a command.

## Preview and build

```sh
uv run mkdocs serve    # live preview at http://127.0.0.1:8000
uv run mkdocs build    # writes the finished site to site/
```

Publish by copying the contents of `site/` to your web host.

## Starting a new site

1. Copy this folder and rename it for your project.
2. In `mkdocs.yml`, edit the block marked **EDIT THESE FOR YOUR PROJECT**:
   `site_name`, `site_description`, `site_url`, and the `nav` list.
3. Replace `docs/img/figure-placeholder.svg` with your own figure and update the
   reference in `docs/index.md`.
4. Replace the italic placeholder text on each page:

   | File | Page |
   |---|---|
   | `docs/index.md` | Landing page: title, subtitle, figure, overview |
   | `docs/team.md` | People and partner organizations |
   | `docs/data.md` | Datasets, with download or request-access buttons |
   | `docs/publications.md` | Papers by year, plus talks and videos |

5. To drop a page, delete its file and its line in `nav`. To add one, create a
   Markdown file in `docs/` and add a line to `nav`.

The header logo, favicon, footer, and theme are shared across projects and
normally need no changes. The logo files are in `docs/assets/`.

## Updating MkDocs

The theme version is pinned in `pyproject.toml`. To upgrade, change the version
there and run `uv lock`.
