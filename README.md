# DAF-MIT AI Accelerator project websites

One repository, one GitHub Pages site, many project websites. Each project is a
folder under `projects/` holding plain Markdown pages; a landing page at the
top of the site links to every project. Push to `main` and GitHub Actions
rebuilds and publishes everything.

Live site: <https://mit-ai-accelerator.github.io/project-website-template/>

| Path on the site | Comes from |
|---|---|
| `/` | `landing/`, a directory of projects generated at build time |
| `/betternetworks/` | `projects/betternetworks/`, the [Better Networks](https://betternetworks.mit.edu/) site |
| `/fastai/` | `projects/fastai/`, the Fast AI site |
| `/<slug>/` | `projects/<slug>/`, any project you add |

Built with [MkDocs](https://www.mkdocs.org/) and the
[Material](https://squidfunk.github.io/mkdocs-material/) theme.

## Requirements

Only [uv](https://docs.astral.sh/uv/getting-started/installation/). It installs
the pinned versions from `uv.lock` into a local `.venv/` the first time you run
a command.

## Adding a project

1. Create the folder from the blank template pages:

   ```sh
   scripts/new_project.sh my-project "My Project"
   ```

   The slug (`my-project`) becomes the folder name and the URL path.

2. In `projects/my-project/mkdocs.yml`, set `site_description` and the `nav`
   list. Everything else is inherited from the root `mkdocs.yml`.

3. Replace the italic placeholder text in `projects/my-project/docs/`:

   | File | Page |
   |---|---|
   | `index.md` | Landing page: title, subtitle, figure, overview |
   | `team.md` | People and partner organizations |
   | `data.md` | Datasets, with download or request-access buttons |
   | `publications.md` | Papers by year, plus talks and videos |

   Optional pages `education.md` and `tech-transitions.md` can be copied from
   `docs/` and added to `nav`. Look at `projects/betternetworks/` and
   `projects/fastai/` for filled-in examples.

4. Preview the one project while editing:

   ```sh
   uv run mkdocs serve -f projects/my-project/mkdocs.yml
   ```

5. Open a pull request. The check workflow builds every site; once merged to
   `main`, the deploy workflow publishes it and the landing page picks the new
   project up automatically.

## Previewing the whole site

```sh
uv run python scripts/build_site.py --serve
```

builds the landing page and every project into `site/` and serves it at
<http://127.0.0.1:8000/>, laid out exactly as on GitHub Pages.

## Publishing

The workflows in `.github/workflows/` run `scripts/build_site.py` and publish
`site/` to GitHub Pages on every push to `main`. One-time setup: in the
repository, open **Settings → Pages → Build and deployment** and set
**Source** to **GitHub Actions**.

To test a branch before merging, run the "Deploy site to GitHub Pages"
workflow from the Actions tab with that branch selected. It replaces the live
site until the next push to `main`.

If a project later gets its own domain (as Better Networks has), copy its
folder to a repository of its own, set `site_url`, and add a `docs/CNAME`
file; the template works standalone too.

## Layout

```
mkdocs.yml               shared settings every project inherits; the "EDIT THESE"
                         block holds placeholders used only by the blank template
docs/                    blank template pages, copied by scripts/new_project.sh
projects/<slug>/         one project site: mkdocs.yml (name, description, nav)
                         and docs/ with its pages, images, and a copy of the
                         shared assets/ and stylesheets/
landing/                 the top-level directory page; its index.md is generated
scripts/build_site.py    builds landing + all projects into site/
scripts/new_project.sh   scaffolds a new project folder
.github/workflows/       check on pull requests, deploy on push to main
```

The header logo, favicon, footer, and theme are shared and normally need no
changes. The logo files live in `docs/assets/` and are copied into each
project. The landing-page title and tagline style comes from
`docs/stylesheets/extra.css`.

## Updating MkDocs

The theme version is pinned in `pyproject.toml`. To upgrade, change the version
there and run `uv lock`.
