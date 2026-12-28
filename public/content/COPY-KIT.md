# HabitatX content kit

Use these folders to replace demo content without changing page templates.

## Site-wide details

Edit `site.json`:

- `email`, `phoneDisplay`, `whatsappUrl`
- `office.en` and `office.bn`
- `portfolioPdf` path
- `mapEmbed` when a Google Map iframe URL is available

## Language

- English strings: `i18n/en.json`
- Bangla strings: `i18n/bn.json`

Keep keys the same. Project names stay in the project files and are not translated unless you choose to.

## Colour palette

Tokens live in `public/styles.css`:

- Soft Grey `#E9E9E9` — page and section backgrounds
- Warm Sand `#D1C485` — accents, highlights, primary buttons
- Taupe Grey `#8C8278` — secondary text, borders, muted UI
- Black `#000000` — headings and body type
- Charcoal Brown `#44403C` — footer, CTA band, hero overlay

Showcase cards (projects, team, video thumbnails) are compact 1:1 frames. Approximate sizes: project covers 148px on phones and 216–224px on desktop; team 140–192px (founders up to ~232px); video playlist thumbs 60–72px. The In Motion player and project-detail galleries stay landscape. Pointer devices show a light charcoal/taupe veil that clears on hover.

## Team

Edit `team/team.json`. Photographs live in `team/team photos/` and are matched by name (for example `Waseque Shakil.png`). Do not invent missing roles or biographies.

`team.html` splits **Founders** (Waseque Shakil, Nafisa Tasnim) from **Studio team**.

## Videos (homepage In Motion)

Edit `videos.json`:

```json
{
  "videos": [
    {
      "title": "Project film title",
      "youtubeId": "YouTube_ID",
      "src": "",
      "thumbnail": ""
    }
  ]
}
```

Use `youtubeId` or a local file in `src` (for example `content/videos/studio.mp4`). The homepage section stays hidden until at least one playable video is listed. Playback is user-controlled (no autoplay).

## Projects

Each project is a folder:

```
projects/architecture/{slug}/
  project.json
  cover.jpg          (or .png / .webp / .svg)
  gallery/01.jpg
  gallery/02.jpg
  index page lives at public/projects/{category}/{slug}/index.html
```

1. Copy an existing project folder.
2. Rename the folder to the new slug.
3. Replace `project.json`, cover, and gallery images. Keep `cover` and `gallery` in `project.json` as filenames relative to that project folder, for example `"cover.svg"` or `"cover.jpg"`.
4. Copy `public/projects/architecture/gulshan-residence/index.html` into `public/projects/{category}/{new-slug}/index.html` and update `data-category` and `data-slug` on `<body>`.
5. Run `python3 scripts/sync_projects.py` from the repository root. This refreshes `projects.json`, updates `cover` / `gallery` in each `project.json`, creates `public/projects/.../index.html`, and removes stale demo pages.

## Local preview (required)

Do **not** open `public/index.html` directly in the browser (`file://`). Navigation and project grids load JSON with `fetch()`, which browsers block on local files, so headers, projects, language, and calculators will fail.

From the repository root:

```bash
cd public
python3 -m http.server 4173
```

Then open [http://127.0.0.1:4173/](http://127.0.0.1:4173/) (or `http://localhost:4173/`).

Alternatively, with Node installed:

```bash
npx --yes serve public -l 4173
```

Cloudflare Pages uses the same `public/` folder via `wrangler.toml`.

## GitHub Pages

The repo deploys `public/` on every push to `main` via GitHub Actions (see the root `README.md`).

Published URL: `https://tanzeemwaseq.github.io/Habitat-X-Demo/`

In the GitHub repository, set **Settings → Pages → Source** to **GitHub Actions** once before the first deploy.

Architecture types used by filters: `residential`, `commercial`, `institutional`.
Statuses: `completed`, `ongoing`, `conceptual`.

Set `"featured": true` in `project.json` to show a project on the homepage. Featured work is grouped by Architecture and Interior.

## Estimator

`estimator-rates.json` holds **demo** rates only. Replace the numbers after HabitatX approves a fee model. Keep `"demo": true` until then.

## Downloads

Replace `downloads/habitatx-company-profile.pdf` with the approved studio PDF. Keep the filename or update `site.json`.

## Images

Drop approved photography over the placeholder files. Keep similar crops: covers are 4:5 on cards and 3:2 or 16:10 in galleries.
