# Morphisms of Varieties

**Reconstruction, Realization, and Deformation**

This source distribution contains the independent English graduate text. Its eleven parts contain 36 chapters and 166 numbered sections. Three appendices, solutions to selected exercises, a bibliography and two indexes follow the main text. The complete book can be built without either case manuscript or the longer research supplement.

## Building the book

The main file is Morphisms-of-Varieties.tex. Run the following from the directory containing it, with Python 3.10 or later and Tectonic on the path.

    python3 -B tools/build.py

The Python script needs only the standard library. Tectonic uses XeTeX and may download TeX packages on first use. After the required resources are cached, the script accepts --cached for offline use. The resulting Morphisms-of-Varieties.pdf appears beside the main file. The script rebuilds the subject index if pagination changes.

For a direct build, run the following in this directory.

    tectonic Morphisms-of-Varieties.tex

The supplied subject index is already populated for the working edition. When editing, run the Python command above to refresh its page numbers. The original vector drawing on the cover is part of the TeX source.

## Editing

- Chapters and appendices are separate UTF-8 files in chapters and appendices.
- Front matter, the drawing, worked solutions and symbols are in front.tex, cover.tex, solutions.tex and notation.tex.
- Part introductions and reading lists are in generated/intro-*.tex and generated/list-*.tex. Chapter titles and order are in generated/body.tex. Appendix titles are in generated/appendices.tex.
- Section titles and numbered references to the separately paginated Supplement are in generated/labels.tex. These references are fixed to the accompanying working edition of Pullback Fibres of Morphisms of Varieties. The supplement is optional for building the textbook.
- The selected bibliography is in generated/biblio.tex. Only generated/subject.tex is automatically rewritten by the stand-alone build.
- The commands worked and answer take the same exercise number to create links in both directions. Update both when renumbering a worked problem.

This is a working manuscript for mathematical review. Its format follows graduate textbook conventions. No publisher affiliation or peer review is implied.
