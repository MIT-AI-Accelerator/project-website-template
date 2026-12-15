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

Publish by copying the contents of `site/` to your web host, or let GitHub
Pages do it (see below).

## Worked example

`examples/betternetworks/` is the [Better Networks](https://betternetworks.mit.edu/)
site rebuilt on this template, so you can see every page filled in. Its
`mkdocs.yml` inherits the shared settings from the root and overrides only
the name, description, URL, and nav. Preview it with:

```sh
uv run mkdocs serve -f examples/betternetworks/mkdocs.yml
```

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
   | `docs/education.md` | Optional: videos, courses, tutorials |
   | `docs/tech-transitions.md` | Optional: open source, standards, adopters |

   The two optional pages are commented out in `nav`; uncomment a line to
   show the page, or delete the file if the project never needs it.

5. To drop a page, delete its file and its line in `nav`. To add one, create a
   Markdown file in `docs/` and add a line to `nav`.

The header logo, favicon, footer, and theme are shared across projects and
normally need no changes. The logo files are in `docs/assets/`. The large
title and tagline on the landing page come from `docs/stylesheets/extra.css`;
add any further project styling there.

## Publishing with GitHub Pages

The workflows in `.github/workflows/` build the site with `mkdocs build --strict`
on every pull request and publish it to GitHub Pages on every push to `main`.
To turn publishing on for a new repository:

1. In the repository, open **Settings → Pages → Build and deployment** and set
   **Source** to **GitHub Actions**.
2. Set `site_url` in `mkdocs.yml` to `https://<org>.github.io/<repo>/`.
3. Push to `main`. The site is live about a minute later.

For a custom domain such as `project.mit.edu`, add a `docs/CNAME` file
containing the domain, set `site_url` to match, and point the domain's DNS at
GitHub Pages following the
[GitHub documentation](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site).
Projects hosted elsewhere can delete `deploy.yml` and keep `check.yml`.

## Updating MkDocs

The theme version is pinned in `pyproject.toml`. To upgrade, change the version
there and run `uv lock`.
