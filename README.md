# Bonava Limited website

Static site for [bonava.co.ke](https://bonava.co.ke). Plain HTML/CSS/JS. Pages are generated from `src/`.
Hosted on GitHub Pages from the `main` branch; the `CNAME` file sets the custom domain.

## Preview locally

```bash
python -m http.server 8125
```

Then open http://localhost:8125

## Editing

- Page content: `src/pages/*.html`; shared header, menu and footer: `src/layout.html`
- After editing anything in `src/`, run `python build.py` and commit the generated pages too
- Styles: `assets/css/style.css`
- Photos: `assets/img/` (sources and licences in `CREDITS.md`)

The quote form has no backend; it opens the visitor's email app addressed to info@bonava.co.ke.

## Still open

- The ICT page wording is a draft until the ICT company profile arrives.
- The "B" logo is a proposal; swap in the company logo when there is one.
- Replace stock photos with the company's own when available.
