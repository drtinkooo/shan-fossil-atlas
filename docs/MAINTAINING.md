# Maintaining the atlas

## How publishing works

GitHub Pages serves the `main` branch from its top folder. Every push to `main` updates https://drtinkooo.github.io/shan-fossil-atlas/ within a few minutes. There is no server or build on GitHub: the page is built on your computer and committed. The empty `.nojekyll` file tells GitHub to serve the files as they are.

## Make a change

1. Edit `src/content.py` for content, or `src/template.html` for layout.
2. Run `python src/build.py`. It needs Python 3.9 or later and no packages. It stops with an error if a reference, image or DOI record is missing.
3. Open `index.html` and look at the result.
4. Run the checks (below).
5. Publish:

   ```
   git add -A
   git commit -m "Describe the change"
   git push
   ```

Do not edit `index.html` directly. The next build overwrites it.

## Add a site

Add an `S(...)` line in `src/content.py`:

```python
S('short-id', 'Site name', 22.10, 96.62, P, 'Devonian', 'Eifelian', 'Rock unit',
  ['Genus species', 'Another sp.'], ['reference-key'], 'Optional note')
```

`P` is a published position, `A` an estimate and `D` an area only. A fossil name links to its sheet when it matches the sheet's name exactly. The build works out whether the site lies in Shan State.

## Add a fossil

Add a `T(...)` entry. In order: id, name, author, group, period, age, appearance, size, occurrence, significance, reference keys. Optional: `imgs`, `corr` (keys of global studies), `genus` (for worldwide records) and `tag`. If the appearance is general knowledge and not from the cited paper, add the id to `GENERAL` so the sheet says so.

## Add a photo

1. Check that the paper's licence allows reuse. Being free to read is not enough.
2. Save a JPEG in `images/`, at most about 1,100 pixels on the long side.
3. Add `I('file-name-without-.jpg', 'Caption with specimen number and magnification', 'reference-key')` to the fossil's `imgs`.
4. Add the file to `docs/LICENSES.md`.

## Add a reference

- **Open paper on Shan State:** add it to `OA`, with its licence and `images` or `data`, and to `papers/README.md`.
- **Global study:** add a `g(...)` line with its DOI, place, coordinates, period, type of evidence and basis. Do not add the PDF.
- Both need a record in `src/data/doi_metadata.json`. Copy the shape of an existing one, using details from `https://api.crossref.org/works/<DOI>`. Set `handle` to `1` only after the DOI opens at `https://doi.org/<DOI>`.

## Run the checks

```
pip install playwright
playwright install chromium
python tests/check.py
```

To check the published site instead of your copy:

```
python tests/check.py https://drtinkooo.github.io/shan-fossil-atlas/
```

The script tests images, search, filters, both map views, every fossil sheet and site panel, the phone layout, and looks for script errors.

## If the site does not update

- Look at **Settings → Pages** in the repository. The source should be `main`, folder `/ (root)`.
- Look at the **Actions** tab for a failed "pages build and deployment" run.
- Reload with Ctrl+F5. Browsers can keep an old copy for about ten minutes.
