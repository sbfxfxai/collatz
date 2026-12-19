# Publishing This Site on GitHub Pages

The `site/` directory is a self-contained, dependency-free GitHub Pages bundle.
Everything needed to publish is inside it — no Jekyll, no build step.

## Option A — `gh-pages` branch (recommended for this repo)

```bash
cd collatz-models

# create an orphan branch containing only the site
git checkout --orphan gh-pages
git rm -rf .
cp -r site/* .
git add -A
git commit -m "GitHub Pages: certificate verification landing page"
git push origin gh-pages
```

Then on GitHub: **Settings → Pages → Source: Deploy from a branch → `gh-pages` / `(root)`**.

Your site will be live at `https://<username>.github.io/<repo>/`.

## Option B — `docs/` folder on `main`

```bash
cd collatz-models
git checkout -b gh-pages-docs
mkdir -p docs
cp -r site/* docs/
git add docs
git commit -m "Add GitHub Pages site under docs/"
git push -u origin gh-pages-docs
# open a PR and merge into main, then enable Pages from /docs on main
```

## Files included

| File | Purpose |
|---|---|
| `index.html` | Landing page: abstract, key results, downloads, verification instructions |
| `Collatz.pdf` | The report PDF (the file you attached) |
| `WHITE_PAPER.md` | Full manuscript in Markdown |
| `paper.tex` | arXiv-ready LaTeX source |
| `certificate_verifier.py` | Standalone zero-dependency verifier |
| `first_prefix_tree_k18.json` | Depth-18 certificate dataset (312 KB) |
| `extremal_M_1_to_100.csv` | Extremal threshold table through depth 100 |
| `max_threshold_witnesses.json` | Depth-8 extremal witness |
| `CITATION.cff` | Citation metadata |

## Notes

- `certificates_k18.json` (56 MB) is intentionally excluded — it exceeds what
  GitHub Pages serves well. Keep it in the main repo for cloning instead.
- The verifier works identically on the Pages site: visitors can download
  `certificate_verifier.py` plus `first_prefix_tree_k18.json` and run
  `python certificate_verifier.py first_prefix_tree_k18.json` locally.
- No DOI is assigned by GitHub Pages. For a citable archived version, sync a
  release to Zenodo (GitHub–Zenodo integration) and cite that DOI in the
  LinkedIn post.
