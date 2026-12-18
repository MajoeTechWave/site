# Majoe TechWave website
Static, no-framework site (fast, no dependencies). `public/` is the deployable site; `build.py` regenerates every page from one content file.

## Structure
- `build.py` – all page content, SEO tags, schema, sitemap, robots, manifest. Edit, then run `python3 build.py`.
- `public/style.css`, `public/app.js` – styles, mobile menu, form handling.
- `tools/make_assets.py` + `tools/logo-source.png` – regenerate logo, favicons, Apple icon, social image (`pip install pillow numpy`).
- `netlify.toml` – publish dir + security/cache headers.

## Deploy on GitHub Pages (recommended setup for this repo)
The workflow in `.github/workflows/pages.yml` builds and publishes the site on every push to `main`. It works out your site address and sub-path from the repo name, so nothing needs editing.
1. Push this folder to your repo (`main` branch): `git add . && git commit -m "Majoe TechWave site" && git push`.
2. On GitHub: **Settings > Pages > Build and deployment > Source: GitHub Actions**.
3. Open the **Actions** tab, wait for "Deploy to GitHub Pages" to turn green, then visit `https://YOUR-USERNAME.github.io/REPO-NAME/` (a repo named `YOUR-USERNAME.github.io` is served at the root address).
4. **Forms:** the contact and audit forms email majoetechwave@gmail.com through FormSubmit. Submit a test form once and click the activation link FormSubmit emails you; after that every inquiry arrives in your inbox. (Check spam on the first one.)
5. **Custom domain later:** add it under Settings > Pages, then in `pages.yml` set `SITE_URL` to your domain and `BASE_PATH` to an empty string.

## Add or change your work (portfolio)
1. Put the screenshot in `tools/originals/` named after the project, e.g. `real-estate-3.jpg`.
2. `python3 tools/prepare_images.py` (needs `pip install pillow`) creates the optimized images in `public/img/work/`.
3. In `build.py` add a line to `WORKS` (id = the file name without extension, `i` = industry key from `INDS`, title, description, 3 tags). The first two works of each industry appear in that industry's pop-up; all appear on Our Work.
4. `python3 build.py`, commit and push. Your photo is `tools/originals/founder.webp`; service card images are the `svc-*` files.

## Deploy (GitHub + Netlify)
```
git init && git add . && git commit -m "Majoe TechWave website"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/majoe-techwave.git
git push -u origin main
```
Netlify: Add new site > Import from GitHub > pick the repo > build command empty, publish directory `public` > Deploy.

## Configure after deploying
1. **Form emails:** Netlify > Site configuration > Forms > Form notifications > add your email for the `contact` and `audit` forms. Spam protection = honeypot (add Netlify reCAPTCHA/Turnstile later if needed).
2. **Domain:** `S` at the top of `build.py` is `https://majoetechwaves.netlify.app` (matches your live site). If you add a custom domain, change `S`, run `python3 build.py`, commit, push.
3. **Search Console:** submit `/sitemap.xml`.
4. **Add real content:** project screenshots/links (`PROJ` in build.py), testimonials and case studies only when genuine, limousine/transportation photos, blog posts, and have the privacy page reviewed.

## Netlify instead?
Still supported: with no environment variables set, `build.py` produces the Netlify version (root paths, Netlify Forms). Use the Netlify steps above and ignore the GitHub Actions workflow (or delete `.github/`).
