# Soumya Ranjan Praharaj — Developer Portfolio

The complete static site is in **dist/**. It includes the homepage, About, Experience, the Work index, five case studies, media, local fonts and scripts, and the downloadable portfolio PDF.

## Run locally
From this folder, run:

```sh
python -m http.server 8000 --directory dist
```

Then open http://localhost:8000. On Windows, you can use `py` in place of `python`. No JavaScript install or build step is required to preview the included site.

## Edit
- Page copy, navigation and project data: `build_portfolio.py`
- Base HTML and visual markup: `home-template.html`
- Styles and motion: `dist/style.css` and `dist/site.js`
- Images: `dist/media/`; the About page uses `profile.webp`.

After editing the generator or template, run `python build_portfolio.py` from this folder. This regenerates the HTML, not the media or downloadable PDF. You can edit generated pages directly if you do not intend to regenerate them.

Deploy **dist/** to the root of a static hosting site. The ZIP does not carry the hosted site's private access settings, so set your desired access before deploying elsewhere.

## Third-party assets
GSAP and ScrollTrigger, Locomotive Scroll, and the font files are bundled locally for this site. Package versions are recorded in `motion-dependencies.lock.json`. Font licenses are in `dist/media/`; the GSAP license reference is in the vendored script headers. The About page uses the supplied LinkedIn portrait.
