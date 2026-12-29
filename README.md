# Hamrah Partners website

A plain HTML and CSS site with eleven pages and one small script, for the numbers carousel. It has no tracking and needs no packages.

- `site/` holds the finished website. Upload the contents of this folder to go online.
- `source/content.py` holds the text of every page and the framework drawing. `source/build.py` holds the page template (Python 3.12 or newer). `source/base.css` and `source/pages.css` hold the design.
- `source/stats.json` holds the numbers in the carousel, each with its source and date. Change them there.
- `source/draw-talking.py` and `source/logo.py` draw the Home picture and the logo. You only need them to change that art.

After changing anything in `source/`, rebuild `site/`:

```
python3 source/build.py site preview.html
```
