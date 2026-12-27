# Writing a chapter

The printed book and website share the chapter and section titles in
`../proposal/Contents.tex`. Each section number occurs once, immediately
under the corresponding chapter. Keep the existing identifiers when
revising a statement. Both explicit labels and the positions of unlabeled
examples within a section can have permanent links.

Begin with a mathematical situation in which the reader can do a
calculation. State the question that makes the next definition useful.
When a standard result enters the argument, give its hypotheses where
it is used and a precise reference. The chapter should explain the
mathematical argument in its own right. Use the research volume for
longer proofs and extensions, and say which step is supplied there.
Use American spelling throughout the graduate text.

A chapter in `chapters/chNN.tex` has no preamble or chapter command.
The driver supplies the title and the chapter label. The two arguments
of `\roadmap` are printed as a continuous opening paragraph. The first
asks a precise question and the second gives a mathematical idea for
answering it. Both must read naturally as prose.

```tex
\lead{A morphism of the projective line to itself acts on top
cohomology by multiplication by its degree.}
\topic{1}
\roadmap{Which integers can occur?}
{It suffices to take the inverse image of one point.}
...
\begin{problems}
\item\label{problem:1.1} ...
\item\worked{1.2} ...
\end{problems}
\hint{1}{...}
\reading{...}
```

Each chapter and each appendix has at least one worked exercise.
Write its solution in `solutions.tex`, beginning with
`\answer{1.2}{Short title}`. Give a separate numbered hint for
every exercise without a full solution. A worked exercise may have a
hint as well. Keep solutions, labels and hints in numerical order.
The strict build checks these conditions. The PDF check follows the
links in both directions.

Use the environments theorem, proposition, lemma, corollary, example,
definition, remark, question and proof. Identify new statements with
a unique label such as `\label{txt:overlattice}`. Refer to chapters
and sections by `Chapter~\ref{ch:8}` and `Section~\ref{sec:8.2}`.
The common macros are defined in `Morphisms-of-Varieties.tex`. Use
`\ix{finite morphism}` in the paragraph introducing a subject.
The argument is plain English. Use lowercase except for proper names.
It is an index entry and adds no words to the printed paragraph.

Citations use `\cite`. Check the shared research bibliographies and
`../references.tex` before adding an entry in a local file ending
in `-bib.tex`. The local file contains bibliographic items only.
A label such as `\supp{sj:main}` is resolved against the compiled
research volume. Use it where the argument depends on that result.
Do not copy a theorem number from an earlier PDF.

For a local check run `python3 -B monograph/graduate/tools/build.py --strict --cached`
from the project root, followed by the draft web build. The final
edition also checks the bibliography, internal PDF links, the permanent
tag registry and the extracted source packages.
