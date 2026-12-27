# The web edition of Morphisms of Varieties

Read the [online edition](https://suanimath.github.io/morphisms-of-varieties/) or visit
[Downloads and sources](https://suanimath.github.io/morphisms-of-varieties/downloads.html)
for the books, original papers, research drafts and source packages.

## Read offline

Download the [offline reader ZIP](https://github.com/Suanimath/morphisms-of-varieties/raw/refs/heads/main/project/output/Morphisms-of-Varieties-Web.zip).
Extract the archive and open `Morphisms-of-Varieties/index.html` in a browser. Keep the extracted
directory together so that the relative links continue to work.

The ZIP includes the textbook, the full research volume, tagged HTML entries, fonts, formulae,
cross-references and the local search index. Search and the reference explorer use JavaScript.
The text, equations, contents and tag index remain readable with JavaScript disabled.

The companion editions, original papers, drafts and source archives on the downloads page link
to GitHub and require a connection. To keep those files offline too, download or clone the
[whole repository](https://github.com/Suanimath/morphisms-of-varieties) and look in `project/`.
The reading copy is at the repository root. The research drafts are unrefereed and some of their
statements have changed in the current books.

## Build the reader

From a repository clone, enter `project/` first. The [project instructions](../README.md)
cover the book build dependencies. The site generator uses Python 3.10 or newer and Node.js.
KaTeX and the fonts are included under `web/assets/`. The generator typesets formulae locally
and retains their TeX sources in the MathML annotations.

```sh
python3 -B tools/edition.py --build --verify
python3 -B web/build.py --zip
python3 -B web/build.py --check
```

The first command supplies the PDFs and the LaTeX labels needed for page links. The second
creates `output/site/` and `output/Morphisms-of-Varieties-Web.zip`. The last command checks the
generated pages, internal links, anchors, mathematical annotations and reference graph.
The ZIP contains exactly the reader directory under one enclosing folder. Packaging the other
editions and publishing the combined repository are separate steps described in the
[release instructions](../tools/pages.md).

## Preview edits and preserve citations

```sh
python3 -B web/build.py --draft
python3 -B web/build.py --draft --check
```

Open `tmp/web/preview/index.html`. Draft builds leave `output/site/` and the persistent tag
registry untouched. A provisional tag can change before release. The mapping from source labels
to permanent tags lives in [tags.json](tags.json). Preserve a tag when a label is renamed.
For newly introduced entries, review the labels before using the builder's `--update-tags`
option and inspect the resulting registry changes.

## Verify a repository download

Run this command from the repository root, one level above `project/`.

```sh
sha256sum --check --strict --quiet project/FILES.sha256
```

The [file list](../FILES.sha256) covers the complete repository snapshot except itself.
The separate [output checksums](../output/SHA256SUMS) apply to the packaged book editions.
