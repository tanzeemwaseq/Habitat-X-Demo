# HabitatX — design demo (static site)

Static marketing site for HabitatX. All pages and assets live in [`public/`](public/).

**Palette:** Soft Grey `#E9E9E9`, Warm Sand `#D1C485`, Taupe Grey `#8C8278`, Black `#000000`, Charcoal Brown `#44403C`.

**Homepage:** hero slideshow, featured architecture and interior projects, In Motion video playlist (when `content/videos.json` has entries), and a compact studio introduction.

A floating “Let’s Discuss Your Project” control sits bottom-right on every page except Contact.

## Local preview

Do not open `index.html` directly (`file://`). The site loads JSON with `fetch()`, which needs an HTTP server:

```bash
npm run serve
```

Open [http://127.0.0.1:4173/](http://127.0.0.1:4173/).

## GitHub Pages

**Live URL (after setup):** [https://tanzeemwaseq.github.io/Habitat-X-Demo/](https://tanzeemwaseq.github.io/Habitat-X-Demo/)

1. On GitHub, open **Settings → Pages**.
2. Under **Build and deployment**, set **Source** to **GitHub Actions**.
3. Push to `main` (or run the **Deploy GitHub Pages** workflow manually under **Actions**).

The workflow [`.github/workflows/deploy-github-pages.yml`](.github/workflows/deploy-github-pages.yml) uploads the `public/` folder. [`public/.nojekyll`](public/.nojekyll) disables Jekyll so every file (including underscored paths) is published as-is.

Asset paths are relative, so the site works at the project URL above without extra base-path configuration.

## Content and projects

See [`public/content/COPY-KIT.md`](public/content/COPY-KIT.md). After adding or renaming projects:

```bash
python3 scripts/sync_projects.py
```

## Cloudflare Pages (optional)

[`wrangler.toml`](wrangler.toml) still points `pages_build_output_dir` at `public/` if you deploy to Cloudflare instead of or in addition to GitHub Pages.