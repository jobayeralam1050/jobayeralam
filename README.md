# Jobayer Alam: portfolio website

Built with Eleventy (free, static). No paid hosting or APIs.

## Publish on GitHub Pages
1. Create a free GitHub account, then a repository named `YOURUSERNAME.github.io`.
2. Upload everything in this folder. Include the hidden `.github` folder. If your browser upload skips it,
   use "Add file > Create new file", type `.github/workflows/deploy.yml` and paste the contents.
3. Repository Settings > Pages > Source: **GitHub Actions**.
4. Open the Actions tab and wait for the green tick. Your site is at `https://YOURUSERNAME.github.io`.

## Or Cloudflare Pages
Connect the repository, set build command `npm run build` and output directory `_site`.

## Custom domain (the domain itself costs money; hosting stays free)
Add it under Settings > Pages > Custom domain (GitHub) or Custom domains (Cloudflare), follow the DNS
instructions shown, then set `site_url` in `src/_data/site.yaml`.

## Editing (all possible in the GitHub website)
| To change | Edit |
|---|---|
| Any text, role, publication, article, link | `src/_data/site.yaml` |
| Photo | replace `src/assets/jobayer-alam.jpg` |
| CV | replace `src/assets/Jobayer_Alam_CV.pdf` (or run `python make_cv.py`) |
| Logos | upload to `src/assets/logos/`, set `logo:` in site.yaml |
| New blog post | copy `POST_TEMPLATE.md` to `src/blog/posts/my-title.md` |
| Colours | top of `src/assets/style.css` |

The CV does **not** update automatically when you edit site.yaml.

## Before you share the site
- [ ] Add email and LinkedIn (and other profiles you really have)
- [ ] Check the About text and research description are accurate
- [ ] Add co-authors to the conference research, if any
- [ ] Set `show_placeholders: false`

## Run on your computer (optional)
Install Node.js, then `npm install` and `npm start`.
