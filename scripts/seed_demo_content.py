#!/usr/bin/env python3
"""Create labeled demo project folders, detail pages, and a placeholder PDF."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
CONTENT = PUBLIC / "content" / "projects"

PROJECTS = [
    {
        "category": "architecture",
        "slug": "gulshan-residence",
        "name": "Gulshan Residence",
        "type": "residential",
        "location": "Gulshan, Dhaka",
        "year": "2024",
        "status": "completed",
        "featured": True,
        "scope": {
            "en": "Architecture, interiors coordination",
            "bn": "স্থাপত্য, অভ্যন্তর সমন্বয়",
        },
        "description": {
            "en": "Demo project. A family house organised around a shaded court, with deep openings and a clear sequence from street to garden. Replace this text with the approved project description.",
            "bn": "ডেমো প্রকল্প। ছায়াঘেরা প্রাঙ্গণকে কেন্দ্র করে সাজানো একটি পারিবারিক বাড়ি। অনুমোদিত বিবরণ দিয়ে এই লেখা প্রতিস্থাপন করুন।",
        },
    },
    {
        "category": "architecture",
        "slug": "dhanmondi-courtyard",
        "name": "Dhanmondi Courtyard House",
        "type": "residential",
        "location": "Dhanmondi, Dhaka",
        "year": "2023",
        "status": "completed",
        "featured": True,
        "scope": {"en": "Architecture", "bn": "স্থাপত্য"},
        "description": {
            "en": "Demo project. A compact urban house using a central court for light and cross-ventilation. Replace with approved HabitatX copy and photography.",
            "bn": "ডেমো প্রকল্প। আলো ও বায়ু চলাচলের জন্য কেন্দ্রীয় প্রাঙ্গণসহ একটি সংক্ষিপ্ত শহুরে বাড়ি।",
        },
    },
    {
        "category": "architecture",
        "slug": "banani-pavilion",
        "name": "Banani Pavilion",
        "type": "commercial",
        "location": "Banani, Dhaka",
        "year": "2025",
        "status": "ongoing",
        "featured": True,
        "scope": {"en": "Architecture, facade study", "bn": "স্থাপত্য, ফ্যাসাড অধ্যয়ন"},
        "description": {
            "en": "Demo project. A small commercial pavilion with a porous ground floor and shaded upper rooms. Status and drawings should be updated when the project is approved for publication.",
            "bn": "ডেমো প্রকল্প। খোলা নিচতলা ও ছায়াযুক্ত উপরের কক্ষসহ একটি ছোট বাণিজ্যিক প্যাভিলিয়ন।",
        },
    },
    {
        "category": "architecture",
        "slug": "uttara-civic-annex",
        "name": "Uttara Civic Annex",
        "type": "institutional",
        "location": "Uttara, Dhaka",
        "year": "2026",
        "status": "conceptual",
        "featured": False,
        "scope": {"en": "Concept architecture", "bn": "ধারণা স্থাপত্য"},
        "description": {
            "en": "Demo project. A conceptual civic annex exploring shared halls, shaded walks, and a public court. Not a built HabitatX work.",
            "bn": "ডেমো প্রকল্প। ভাগাভাগি হল, ছায়াপথ ও জনপ্রাঙ্গণ নিয়ে একটি ধারণাগত নাগরিক সংযোজন।",
        },
    },
    {
        "category": "architecture",
        "slug": "savar-learning-campus",
        "name": "Savar Learning Campus",
        "type": "institutional",
        "location": "Savar",
        "year": "2025",
        "status": "ongoing",
        "featured": True,
        "scope": {"en": "Architecture, landscape coordination", "bn": "স্থাপত্য, ল্যান্ডস্কেপ সমন্বয়"},
        "description": {
            "en": "Demo project. Teaching rooms arranged around planted courts, with covered walks between buildings. Replace with approved campus information.",
            "bn": "ডেমো প্রকল্প। রোপিত প্রাঙ্গণ ঘিরে শ্রেণিকক্ষ এবং ভবনের মাঝে ছাউনিযুক্ত পথ।",
        },
    },
    {
        "category": "architecture",
        "slug": "chattogram-hill-house",
        "name": "Chattogram Hill House",
        "type": "residential",
        "location": "Chattogram",
        "year": "2022",
        "status": "completed",
        "featured": False,
        "scope": {"en": "Architecture", "bn": "স্থাপত্য"},
        "description": {
            "en": "Demo project. A hillside house stepping with the slope, using thick walls and framed views. Placeholder until studio photography is supplied.",
            "bn": "ডেমো প্রকল্প। ঢাল অনুসরণ করে ধাপে ধাপে একটি পাহাড়ি বাড়ি।",
        },
    },
    {
        "category": "interior",
        "slug": "gulshan-apartment",
        "name": "Gulshan Apartment Interior",
        "type": "residential",
        "location": "Gulshan, Dhaka",
        "year": "2024",
        "status": "completed",
        "featured": True,
        "scope": {"en": "Interior architecture", "bn": "অভ্যন্তরীণ স্থাপত্য"},
        "description": {
            "en": "Demo project. An apartment interior with a quieter material palette, built-in storage, and rooms that open toward the better light. Replace with approved interiors photography.",
            "bn": "ডেমো প্রকল্প। শান্ত উপকরণ, বিল্ট-ইন স্টোরেজ এবং ভালো আলোর দিকে খোলা কক্ষসহ একটি অ্যাপার্টমেন্ট অভ্যন্তর।",
        },
    },
    {
        "category": "interior",
        "slug": "banani-workplace",
        "name": "Banani Workplace",
        "type": "commercial",
        "location": "Banani, Dhaka",
        "year": "2025",
        "status": "ongoing",
        "featured": True,
        "scope": {"en": "Workplace interior", "bn": "কর্মক্ষেত্র অভ্যন্তর"},
        "description": {
            "en": "Demo project. A workplace interior planned around shared tables, quiet rooms, and a clear reception threshold.",
            "bn": "ডেমো প্রকল্প। ভাগাভাগি টেবিল, নিরিবিলি কক্ষ ও স্পষ্ট অভ্যর্থনা নিয়ে সাজানো কর্মক্ষেত্র।",
        },
    },
    {
        "category": "interior",
        "slug": "dhanmondi-cafe",
        "name": "Dhanmondi Cafe Interior",
        "type": "commercial",
        "location": "Dhanmondi, Dhaka",
        "year": "2023",
        "status": "completed",
        "featured": False,
        "scope": {"en": "Hospitality interior", "bn": "আতিথেয়তা অভ্যন্তর"},
        "description": {
            "en": "Demo project. A cafe interior with a long counter, lime plaster, and seating that can shift through the day.",
            "bn": "ডেমো প্রকল্প। লম্বা কাউন্টার, চুনের প্লাস্টার ও দিনভর বদলানো যায় এমন আসনসহ ক্যাফে অভ্যন্তর।",
        },
    },
    {
        "category": "interior",
        "slug": "bashundhara-villa",
        "name": "Bashundhara Villa Interiors",
        "type": "residential",
        "location": "Bashundhara, Dhaka",
        "year": "2024",
        "status": "completed",
        "featured": True,
        "scope": {"en": "Interior architecture, joinery", "bn": "অভ্যন্তরীণ স্থাপত্য, জয়েনারি"},
        "description": {
            "en": "Demo project. Villa interiors coordinated with the architecture: timber joinery, stone floors, and rooms that face the garden.",
            "bn": "ডেমো প্রকল্প। স্থাপত্যের সঙ্গে সমন্বিত ভিলা অভ্যন্তর — কাঠের জয়েনারি, পাথরের মেঝে ও বাগানমুখী কক্ষ।",
        },
    },
    {
        "category": "interior",
        "slug": "motijheel-lobby",
        "name": "Motijheel Lobby",
        "type": "commercial",
        "location": "Motijheel, Dhaka",
        "year": "2026",
        "status": "conceptual",
        "featured": False,
        "scope": {"en": "Lobby and arrival interior", "bn": "লবি ও প্রবেশ অভ্যন্তর"},
        "description": {
            "en": "Demo project. A conceptual lobby study for a commercial building, focusing on arrival, waiting, and a durable material palette.",
            "bn": "ডেমো প্রকল্প। আগমন, অপেক্ষা ও টেকসই উপকরণ নিয়ে একটি বাণিজ্যিক ভবনের ধারণাগত লবি।",
        },
    },
    {
        "category": "landscape",
        "slug": "gulshan-garden-court",
        "name": "Gulshan Garden Court",
        "type": "residential",
        "location": "Gulshan, Dhaka",
        "year": "2024",
        "status": "completed",
        "featured": True,
        "scope": {"en": "Landscape design", "bn": "ল্যান্ডস্কেপ নকশা"},
        "description": {
            "en": "Demo project. A residential garden court with shade trees, a water edge, and paving that stays cool underfoot.",
            "bn": "ডেমো প্রকল্প। ছায়াগাছ, জলের কিনারা ও শীতল পেভিংসহ আবাসিক বাগান প্রাঙ্গণ।",
        },
    },
    {
        "category": "landscape",
        "slug": "savar-campus-grounds",
        "name": "Savar Campus Grounds",
        "type": "institutional",
        "location": "Savar",
        "year": "2025",
        "status": "ongoing",
        "featured": False,
        "scope": {"en": "Campus landscape", "bn": "ক্যাম্পাস ল্যান্ডস্কেপ"},
        "description": {
            "en": "Demo project. Campus grounds linking buildings with planted walks, gathering lawns, and rain gardens.",
            "bn": "ডেমো প্রকল্প। রোপিত পথ, জমায়েতের লন ও বৃষ্টির বাগান দিয়ে ভবনগুলো যুক্ত করা ক্যাম্পাস প্রাঙ্গণ।",
        },
    },
    {
        "category": "landscape",
        "slug": "dhanmondi-terrace",
        "name": "Dhanmondi Roof Terrace",
        "type": "residential",
        "location": "Dhanmondi, Dhaka",
        "year": "2023",
        "status": "completed",
        "featured": False,
        "scope": {"en": "Roof landscape", "bn": "ছাদ ল্যান্ডস্কেপ"},
        "description": {
            "en": "Demo project. A roof terrace with planters, a light pergola, and seating for evening use.",
            "bn": "ডেমো প্রকল্প। টব, হালকা পারগোলা ও সন্ধ্যার আসনসহ ছাদ টেরেস।",
        },
    },
]

PALETTE = {
    "architecture": ("#5d5d41", "#4b5340", "#f4f2ea"),
    "interior": ("#4b342e", "#6a5348", "#f4f2ea"),
    "landscape": ("#5d6a45", "#3f4a32", "#f4f2ea"),
}


def svg(category: str, title: str, variant: int, w: int = 1200, h: int = 1500) -> str:
    a, b, ink = PALETTE[category]
    shift = 40 * variant
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title} placeholder">
  <rect width="100%" height="100%" fill="{a}"/>
  <rect x="{80 + shift}" y="{120 + shift}" width="{w - 220}" height="{h - 280}" fill="none" stroke="{ink}" stroke-opacity="0.35" stroke-width="2"/>
  <rect x="0" y="{int(h * 0.62)}" width="100%" height="{int(h * 0.38)}" fill="{b}" fill-opacity="0.55"/>
  <text x="64" y="{h - 72}" fill="{ink}" font-family="Manrope, sans-serif" font-size="28" letter-spacing="3">PLACEHOLDER</text>
  <text x="64" y="{h - 36}" fill="{ink}" font-family="Manrope, sans-serif" font-size="22">{title}</text>
</svg>
"""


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
    <main id="main" data-project-detail>
      <section class="page-hero wrap">
        <ol class="crumbs">
          <li><a data-crumb-root="index.html" href="../../../index.html" data-i18n="crumb.home"></a></li>
          <li><a href="../../index.html" data-i18n="crumb.projects"></a></li>
          <li><a data-crumb-category href="../../{category}.html"></a></li>
          <li data-crumb-project>{name}</li>
        </ol>
        <p class="eyebrow" data-i18n="projects.{category}"></p>
        <h1 data-project-name>{name}</h1>
        <p class="lede" data-i18n="projects.placeholder"></p>
      </section>
      <section class="section wrap">
        <div class="gallery">
          <div class="frame gallery__main" data-gallery-main></div>
          <div class="gallery__thumbs" data-gallery-thumbs></div>
        </div>
      </section>
      <section class="section--tight wrap">
        <div class="split">
          <div>
            <p data-project-desc></p>
            <p><a class="btn btn--ghost" href="../../{category}.html" data-i18n="project.back"></a></p>
          </div>
          <ul class="meta-list">
            <li><span data-i18n="project.location"></span><strong data-meta-location></strong></li>
            <li><span data-i18n="project.year"></span><strong data-meta-year></strong></li>
            <li><span data-i18n="project.status"></span><strong data-meta-status></strong></li>
            <li><span data-i18n="project.type"></span><strong data-meta-type></strong></li>
            <li><span data-i18n="project.scope"></span><strong data-meta-scope></strong></li>
          </ul>
        </div>
        <p class="section--tight"><span data-i18n="project.next"></span>: <a data-next-project href="../../{category}.html"></a></p>
      </section>
    </main>
    <footer id="site-footer" class="site-footer"></footer>
    <script src="../../../js/layout.js" defer></script>
    <script src="../../../js/projects.js" defer></script>
    <script src="../../../js/gallery.js" defer></script>
    <script src="../../../js/contact.js" defer></script>
  </body>
</html>
"""


def write_pdf(path: Path) -> None:
    # Minimal single-page PDF with HabitatX demo wording.
    content = """BT
/F1 22 Tf
72 720 Td
(HabitatX) Tj
0 -36 Td
/F1 12 Tf
(Architecture  |  Interior  |  Landscape) Tj
0 -28 Td
(Company profile - design demo) Tj
0 -48 Td
(This placeholder PDF stands in for the studio portfolio.) Tj
0 -20 Td
(Replace this file with the approved HabitatX company profile.) Tj
0 -20 Td
(Contact: hello@habitatx.net) Tj
ET
"""
    stream = content.encode("latin-1")
    objects = []
    objects.append(b"1 0 obj << /Type /Catalog /Pages 2 0 R >> endobj\n")
    objects.append(b"2 0 obj << /Type /Pages /Kids [3 0 R] /Count 1 >> endobj\n")
    objects.append(
        b"3 0 obj << /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >> endobj\n"
    )
    objects.append(
        b"4 0 obj << /Length "
        + str(len(stream)).encode()
        + b" >> stream\n"
        + stream
        + b"endstream\nendobj\n"
    )
    objects.append(b"5 0 obj << /Type /Font /Subtype /Type1 /BaseFont /Helvetica >> endobj\n")
    out = bytearray(b"%PDF-1.4\n")
    offsets = [0]
    for obj in objects:
        offsets.append(len(out))
        out.extend(obj)
    xref = len(out)
    out.extend(f"xref\n0 {len(objects) + 1}\n".encode())
    out.extend(b"0000000000 65535 f \n")
    for off in offsets[1:]:
        out.extend(f"{off:010d} 00000 n \n".encode())
    out.extend(
        f"trailer << /Size {len(objects) + 1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode()
    )
    path.write_bytes(out)


def main() -> None:
    for project in PROJECTS:
        folder = CONTENT / project["category"] / project["slug"]
        gallery = folder / "gallery"
        gallery.mkdir(parents=True, exist_ok=True)
        meta = dict(project)
        meta["placeholder"] = True
        meta["cover"] = "cover.svg"
        meta["gallery"] = ["cover.svg", "gallery/01.svg", "gallery/02.svg", "gallery/03.svg"]
        (folder / "project.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        (folder / "cover.svg").write_text(svg(project["category"], project["name"], 0, 1200, 1500), encoding="utf-8")
        (gallery / "01.svg").write_text(svg(project["category"], project["name"] + " / 01", 1, 1600, 1000), encoding="utf-8")
        (gallery / "02.svg").write_text(svg(project["category"], project["name"] + " / 02", 2, 1600, 1000), encoding="utf-8")
        (gallery / "03.svg").write_text(svg(project["category"], project["name"] + " / 03", 3, 1600, 1000), encoding="utf-8")

        page_dir = PUBLIC / "projects" / project["category"] / project["slug"]
        page_dir.mkdir(parents=True, exist_ok=True)
        (page_dir / "index.html").write_text(
            DETAIL_HTML.format(name=project["name"], category=project["category"], slug=project["slug"]),
            encoding="utf-8",
        )

    hero = PUBLIC / "content" / "hero"
    hero.mkdir(parents=True, exist_ok=True)
    slides = [
        ("architecture", "Architecture"),
        ("interior", "Interior"),
        ("landscape", "Landscape"),
        ("architecture", "Studio"),
    ]
    for i, (cat, title) in enumerate(slides, start=1):
        (hero / f"0{i}.svg").write_text(svg(cat, title, i, 1920, 1080), encoding="utf-8")

    downloads = PUBLIC / "content" / "downloads"
    downloads.mkdir(parents=True, exist_ok=True)
    write_pdf(downloads / "habitatx-company-profile.pdf")
    print("Seeded demo projects, hero placeholders, and PDF")


if __name__ == "__main__":
    main()
