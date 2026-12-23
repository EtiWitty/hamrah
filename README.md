# Hamrah Partners website

A plain HTML and CSS site with five pages. It has no tracking and needs no packages.

- `site/` holds the finished website. Upload the contents of this folder to go online.
- `source/build.py` holds the text of every page. `source/base.css` and `source/pages.css` hold the design.

After changing anything in `source/`, rebuild `site/`:

```
python3 source/build.py site preview.html
```
