#!/usr/bin/env python3
"""Rebuild projects.json, refresh image lists in project.json, and sync detail pages.

Each project lives in public/content/projects/{category}/{slug}/ with project.json,
cover image, and optional gallery/ images. Run after renaming folders or adding photos.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
CONTENT = PUBLIC / "content"
PROJECTS = CONTENT / "projects"
OUT = CONTENT / "projects.json"

CATEGORIES = ("architecture", "interior", "landscape")
IMAGE_EXT = {".jpg", ".jpeg", ".png", ".webp", ".svg", ".gif"}
COVER_NAMES = ("cover.jpg", "cover.jpeg", "cover.png", "cover.webp", "cover.svg")

DETAIL_HTML = """<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>{name} — HabitatX</title>
    <meta name="description" content="{name} — HabitatX project." />
    <link rel="icon" href="../../../brand/favicon/favicon.ico" sizes="any" />
    <link rel="icon" type="image/png" sizes="32x32" href="../../../brand/favicon/favicon-brown-32.png" />
    <link rel="apple-touch-icon" href="../../../brand/favicon/apple-touch-icon.png" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600&family=Noto+Sans+Bengali:wght@400;500;600&display=swap" rel="stylesheet" />
    <link rel="stylesheet" href="../../../styles.css" />
  </head>
  <body data-page="project" data-root="../../../" data-category="{category}" data-slug="{slug}">
    <header id="site-header" class="site-header"></header>
    <main id="main" class="project-stage" data-project-detail>
      <div class="wrap project-view">
        <figure class="project-hero">
          <img class="project-hero__blur" data-gallery-blur alt="" aria-hidden="true" />
          <div class="project-hero__stage">
            <img data-gallery-main alt="{name}" />
          </div>
          <div class="project-hero__info" data-project-panel>
            <ol class="crumbs crumbs--compact crumbs--on-dark">
              <li><a data-crumb-root="index.html" href="../../../index.html" data-i18n="crumb.home"></a></li>
              <li><a href="../../index.html" data-i18n="crumb.projects"></a></li>
              <li><a data-crumb-category href="../../{category}.html"></a></li>
              <li data-crumb-project>{name}</li>
            </ol>
            <p class="eyebrow" data-i18n="projects.{category}"></p>
            <h1 data-project-name>{name}</h1>
            <p class="lede" data-project-lede hidden></p>
            <p data-project-desc></p>
            <p class="lede" data-project-facts></p>
            <ul class="meta-list">
              <li><span data-i18n="project.location"></span><strong data-meta-location></strong></li>
              <li data-year-row><span data-i18n="project.year"></span><strong data-meta-year></strong></li>
              <li><span data-i18n="project.status"></span><strong data-meta-status></strong></li>
              <li><span data-i18n="project.type"></span><strong data-meta-type></strong></li>
              <li><span data-i18n="project.scope"></span><strong data-meta-scope></strong></li>
            </ul>
          </div>
          <button class="project-hero__nav project-hero__nav--prev" type="button" data-gallery-prev data-i18n-aria="project.prevImage">‹</button>
          <button class="project-hero__nav project-hero__nav--next" type="button" data-gallery-next data-i18n-aria="project.nextImage">›</button>
        </figure>
        <div class="project-thumbs" data-gallery-thumbs></div>
      </div>
    </main>
    <footer id="site-footer" class="site-footer"></footer>
    <script src="../../../js/layout.js" defer></script>
    <script src="../../../js/projects.js" defer></script>
    <script src="../../../js/contact.js" defer></script>
  </body>
</html>
"""


def rel_public(path: Path) -> str:
    return path.relative_to(PUBLIC).as_posix()


def find_cover(folder: Path) -> Path | None:
    for name in COVER_NAMES:
        candidate = folder / name
        if candidate.is_file():
            return candidate
    for path in sorted(folder.iterdir()):
        if path.is_file() and path.suffix.lower() in IMAGE_EXT:
            return path
    return None


def gallery_relative(folder: Path, cover: Path | None) -> list[str]:
    items: list[str] = []
    if cover:
        items.append(cover.name)
    gallery_dir = folder / "gallery"
    if gallery_dir.is_dir():
        for path in sorted(gallery_dir.iterdir()):
            if path.is_file() and path.suffix.lower() in IMAGE_EXT:
                rel = f"gallery/{path.name}"
                if rel not in items and path.name != (cover.name if cover else ""):
                    items.append(rel)
    return items


def update_project_meta(category: str, folder: Path) -> dict:
    meta_path = folder / "project.json"
    if not meta_path.exists():
        raise FileNotFoundError(f"Missing {meta_path}")

    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    slug = folder.name
    meta["slug"] = slug
    meta["category"] = category

    cover = find_cover(folder)
    gallery = gallery_relative(folder, cover)
    if cover:
        meta["cover"] = cover.name
    meta["gallery"] = gallery

    meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return meta


def manifest_entry(category: str, folder: Path, meta: dict, cover: Path | None, gallery: list[str]) -> dict:
    public_gallery = [rel_public(folder / g) for g in gallery]
    return {
        "slug": meta.get("slug", folder.name),
        "name": meta.get("name", folder.name),
        "category": category,
        "type": meta.get("type", "residential"),
        "location": meta.get("location", ""),
        "year": meta.get("year", ""),
        "status": meta.get("status", "conceptual"),
        "featured": bool(meta.get("featured", False)),
        "placeholder": bool(meta.get("placeholder", False)),
        "cover": rel_public(cover) if cover else "",
        "gallery": public_gallery,
        "path": f"projects/{category}/{folder.name}/index.html",
    }


def write_detail_page(category: str, folder: Path, meta: dict) -> None:
    page_dir = PUBLIC / "projects" / category / folder.name
    page_dir.mkdir(parents=True, exist_ok=True)
    name = meta.get("name", folder.name)
    slug = meta.get("slug", folder.name)
    (page_dir / "index.html").write_text(
        DETAIL_HTML.format(name=name, category=category, slug=slug),
        encoding="utf-8",
    )


def prune_stale_pages(valid: set[tuple[str, str]]) -> list[str]:
    removed: list[str] = []
    for category in CATEGORIES:
        cat_root = PUBLIC / "projects" / category
        if not cat_root.is_dir():
            continue
        for child in cat_root.iterdir():
            if not child.is_dir():
                continue
            key = (category, child.name)
            if key not in valid:
                for path in child.rglob("*"):
                    if path.is_file():
                        path.unlink()
                child.rmdir()
                removed.append(f"projects/{category}/{child.name}")
    return removed


def main() -> None:
    projects: list[dict] = []
    valid: set[tuple[str, str]] = set()

    for category in CATEGORIES:
        cat_dir = PROJECTS / category
        if not cat_dir.is_dir():
            continue
        for folder in sorted(p for p in cat_dir.iterdir() if p.is_dir() and not p.name.startswith(".")):
            meta = update_project_meta(category, folder)
            cover = find_cover(folder)
            gallery = meta.get("gallery", [])
            projects.append(manifest_entry(category, folder, meta, cover, gallery))
            write_detail_page(category, folder, meta)
            valid.add((category, folder.name))

    OUT.write_text(json.dumps({"projects": projects}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    removed = prune_stale_pages(valid)
    print(f"Wrote {len(projects)} projects to {OUT.relative_to(ROOT)}")
    for path in removed:
        print(f"Removed stale page: public/{path}")


if __name__ == "__main__":
    main()