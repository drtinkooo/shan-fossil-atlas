# Atlas of Fossils of Shan State, Myanmar

An interactive atlas of fossils from Shan State and the adjoining Shan Plateau, Cambrian to Pleistocene.

**Open the atlas: https://drtinkooo.github.io/shan-fossil-atlas/**

![The atlas, showing the site map beside a Triassic marine reptile from Lashio](docs/screenshot.png)

## What is in it

- A map of 65 fossil sites, with a world view that links them to comparable faunas elsewhere
- 57 fossil sheets with descriptions, localities, significance and sources; 32 have photos (70 images)
- Search, and filters for period, fossil group and photos
- A correlation table and two faunal similarity charts
- 33 global studies and 11 regional studies, given as bibliographic details and DOI links

## Before you rely on it

This is a curated selection, not a complete record. The descriptions were compiled from the literature with AI assistance (Claude) and **have not been reviewed by a specialist**. Check the cited source before using a detail in research.

Some positions are estimates, and eight sites lie outside today's Shan State. The global studies were not downloaded or read in full. [docs/DATA.md](docs/DATA.md) sets out the sources, evidence and limits.

## Reuse

**Non-commercial use only.** Some images carry non-commercial licences, one of them share-alike. Each image keeps the licence of its source. See [docs/LICENSES.md](docs/LICENSES.md) before you copy anything.

## Run it on your computer

Download the repository and open `index.html` in a browser. It works offline, with no server, installation or API key.

## Change it

| Path | What it is |
|---|---|
| `index.html` | The published page. Generated, so do not edit it by hand |
| `images/` | Specimen images cropped from open-licensed papers |
| `src/content.py` | Sites, fossils, captions and references. Edit this to change the content |
| `src/template.html` | Page layout, style and behaviour |
| `src/data/` | Map outlines, DOI records and Paleobiology Database extracts |
| `src/build.py` | Combines the above into `index.html` |
| `tests/check.py` | Browser checks |
| `papers/` | List of source papers with links. The PDFs are not in the repository |

After editing, run `python src/build.py`, then commit and push. GitHub Pages updates the site by itself. [docs/MAINTAINING.md](docs/MAINTAINING.md) gives the steps for adding a site, fossil, photo or reference.

## Cite

Cite the original papers for any fossil, photo or measurement. To cite the atlas itself, use the "Cite this repository" button on GitHub, which reads [CITATION.cff](CITATION.cff).
