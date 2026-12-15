#!/usr/bin/env python3
"""Build the whole GitHub Pages site into site/.

The result is:

    site/                 landing page listing every project (from landing/)
    site/<project>/       one site per folder in projects/

The landing page's index.md is generated here from each project's
site_name and site_description, so adding a project is just adding a folder
under projects/ with a mkdocs.yml and docs/.

Usage, from the repository root:

    uv run python scripts/build_site.py            # build everything
    uv run python scripts/build_site.py --serve    # build, then serve site/ locally
"""
import http.server
import pathlib
import subprocess
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
PROJECTS = ROOT / "projects"
LANDING = ROOT / "landing"
SITE = ROOT / "site"


def load_project(folder: pathlib.Path) -> dict:
    cfg = yaml.safe_load((folder / "mkdocs.yml").read_text())
    return {
        "slug": folder.name,
        "name": cfg.get("site_name", folder.name),
        "description": cfg.get("site_description", ""),
    }


def write_landing_index(projects: list[dict]) -> None:
    lines = [
        "---",
        "hide:",
        "  - toc",
        "---",
        "",
        "# Project Websites",
        "",
        "Research project websites of the [DAF-MIT AI Accelerator](https://aia.mit.edu/).",
        "",
    ]
    for p in projects:
        lines += [
            f"## [{p['name']}]({p['slug']}/)",
            "",
            p["description"],
            "",
            f"[Open the {p['name']} site]({p['slug']}/){{ .md-button }}",
            "",
        ]
    lines += [
        "---",
        "",
        "*Built from the [project website template]"
        "(https://github.com/MIT-AI-Accelerator/project-website-template).*",
        "",
    ]
    (LANDING / "docs" / "index.md").write_text("\n".join(lines))


def mkdocs_build(config: pathlib.Path, out: pathlib.Path) -> None:
    subprocess.run(
        [sys.executable, "-m", "mkdocs", "build", "--strict", "-f", str(config), "-d", str(out)],
        check=True,
        cwd=ROOT,
    )


def main() -> None:
    projects = sorted(
        (load_project(p) for p in PROJECTS.iterdir() if (p / "mkdocs.yml").exists()),
        key=lambda p: p["name"].lower(),
    )
    if not projects:
        sys.exit("No projects found under projects/.")

    write_landing_index(projects)
    print(f"Landing page lists {len(projects)} project(s): "
          + ", ".join(p["slug"] for p in projects))

    # The landing build cleans site/, so it goes first.
    mkdocs_build(LANDING / "mkdocs.yml", SITE)
    for p in projects:
        mkdocs_build(PROJECTS / p["slug"] / "mkdocs.yml", SITE / p["slug"])

    print(f"\nSite built in {SITE}")

    if "--serve" in sys.argv:
        handler = lambda *a, **kw: http.server.SimpleHTTPRequestHandler(  # noqa: E731
            *a, directory=str(SITE), **kw
        )
        port = 8000
        print(f"Serving http://127.0.0.1:{port}/ (Ctrl-C to stop)")
        http.server.ThreadingHTTPServer(("127.0.0.1", port), handler).serve_forever()


if __name__ == "__main__":
    main()
