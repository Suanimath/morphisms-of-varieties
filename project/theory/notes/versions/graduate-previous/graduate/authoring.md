# Text format

The numbered chapters in `chapters/chNN.tex` have no preamble or chapter command.
The driver supplies the chapter heading and label using the approved contents.
Each file has this structure. Replace the example text and numbers.
    
    \lead{One short paragraph opening with a concrete mathematical question or situation.}
    \topic{1}
    ...
    \topic{2}
    ...
    \topic{3}
    ...
    \topic{4}
    ...
    \begin{problems}
    \item ...
    \item\worked{1.2} ...
    \item ...
    \item ...
    \end{problems}
    \hint{2}{A useful hint or short solution for Exercise 2.}
    \reading{A short reading note. Give bibliographic references, and if useful point to technical proofs in the companion with \supp{cor:finite}.}

Exactly one exercise in each chapter and appendix has a worked solution. Mark its item with \worked{1.2}, replacing the number as needed, and give the solution in solutions.tex with \answer{1.2}{Short heading}. The strict build checks numbering and order. The PDF verifier checks links in both directions.

Chapter 1 also has \topic{5}. The title for every \topic comes from ../proposal/Contents.tex.
The theorem environments are theorem, proposition, lemma, corollary, example, definition, remark, question and proof. Standard book class with amsmath, amssymb, amsthm, xcolor, hyperref. Use \CC, \QQ, \ZZ, \RR, \PP, \FF, \cO, \Perf, \Mor, \Ku for the obvious blackboard bold symbols, structure sheaf, perfect complexes, morphisms and a Kuznetsov component. No other shorthands assumed. Label your own theorems as e.g. \label{txt:norm} with unique names. Use literal chapter numbers in text or Chapter~\ref{ch:8}. Chapter references have no leading zero.
Use \ix{finite morphism} beside the first occurrence of about 5 to 12 key terms per chapter for the linked index, in ordinary text outside headings, at most 1 or 2 terms per paragraph. Argument is plain English, lowercase except names, no hierarchy. Add no printed words with \ix. \supp{cor:finite} generates 'Supplement, Theorem 2.3.2' or similar, automatically numbered from the separate companion Pullback-Fibres.tex. Keep essential arguments self-contained. Use \cite{...} for the bibliography with any existing keys in theory/*/bibliography.tex, theory/surfaces/general-references.tex, monograph/references.tex. Use extra bibliography files with \bibitem entries only for references not there, in the graduate directory as needed. No preamble, section header or thebibliography environment in the extra files. Use American spelling for the textbook. Cross-references and subject entries are generated on a strict build.
