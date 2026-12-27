# Regular mixed surfaces and the group calculations

These checks belong to the surface chapter on integral cohomology in *Pullback Fibres of Morphisms of Varieties*. They apply to free mixed actions in the minimal realization, with irregularity zero. The number of branch points refers to the cover of the sphere by a single curve, with group the factor-preserving subgroup.

The proof for an abelian factor-preserving subgroup, the proof for at least five points and the exclusion of all odd prime orders in the integral kernel are independent of the group catalogues. The four-point faithfulness theorem and the exclusion of a three-point involution over the identity with just one even order are computer-assisted. The computations do not prove faithfulness for all mixed Beauville surfaces.

## Reproduction

Use Python 3.10 or newer without optimization. The group calculations were tested with GAP 4.12.1, the TransGrp 3.6.5 library and the PrimGrp 3.4.4 library. No nonstandard Python package is required. The scripts do not download data. Run from the root of the source tree.

~~~sh
python3 -B theory/checks/mixed/verify.py
~~~

The launcher runs the rational table, the Hurwitz calculation and the larger calculation for the signature with three involution generators. It checks for explicit success messages as well as the exit status. Pass an executable with --gap and an absolute GAP root path list with --gap-root if needed. The latter uses the syntax of GAP's -l option. Both group computations use fresh temporary directories. In particular the Cayley graphs are never written to the source tree. The longer step is the enumeration through transitive degree 27.

The three stages can be selected separately.

~~~sh
python3 -B theory/checks/mixed/verify.py --stage table
python3 -B theory/checks/mixed/verify.py --stage hurwitz
python3 -B theory/checks/mixed/verify.py --stage four
~~~

Only the first stage can run without GAP. Running the general Python checks for the book does not independently verify the two group catalogue calculations. A direct run of four_groups.g creates mixed-groups.jsonl in its current directory. Use a new directory in that case. The command python3 -B theory/checks/mixed/four_groups.py FILE replays the Python part from a saved copy of that output. Such a replay tests only the quotients of the recorded presentations. Checking completeness requires the GAP run as well.

## Proof obligations and expected output

1. The finite arithmetic check in integral-mixed-four.tex uses four_count.py. For every signature allowed by the inequalities it enumerates every assignment of class sizes to the active weights, in increasing order of positive denominators. Rational arithmetic gives the following numbers of tuples, in the order of the table in the proof.

   | High orders | Tuples |
   | --- | ---: |
   | 4, 3 | 4 |
   | 4, 4 | 32 |
   | 4, 5 | 1 |
   | 4, 6 | 22 |
   | 4, 8 | 6 |
   | 4, 12 | 2 |
   | 6, 3 | 2 |
   | 8, 3 | 2 |
   | 12, 3 | 1 |

   The script checks the individual predicates as well as all nine counts.

2. The theorem in integral-mixed-four-end.tex uses four_groups.g. It enumerates actions on one conjugacy class using all transitive groups of the specified degrees, then constructs the presentation from the conjugation relations. It checks both tables of normal closure orders. For the extensions, take one representative per stabilizer orbit on ordered generator pairs. The resulting numbers before identification are as follows.

   | Class size | Order | Presentations |
   | ---: | ---: | ---: |
   | 8 | 256 | 104 |
   | 8 | 512 | 32 |
   | 8 | 1024 | 8 |
   | 12 | 384 | 96 |
   | 18 | 576 | 48 |

   The last row is eliminated in GAP by the odd order of the intersection of the centre and the derived subgroup. Identification by the right Cayley graph, numbered by breadth first search with ordered steps, gives 87 distinct presentations in the first four rows. The records consist of the class size and the flattened array of right neighbours starting at vertex zero.

   The file four_groups.py reconstructs the multiplication tables. Repeated quotient by central involutions gives all relevant smaller quotients of the 2-groups. Including the initial groups gives counts 51, 15, 1 and 48 in the first four rows, respectively. The inertia and class-size conditions leave 18 candidates with class size eight and eight with class size twelve. No candidate passes the remaining central, inertia and product-order conditions. Those are necessary conditions on an automorphism, so an exhaustive search through automorphism groups is unnecessary.

3. Proposition st:mixed-triangle-one in integral-mixed-triangle.tex uses the degree-nine table of the preceding calculation and the file hurwitz.g. For the signature (2,3,7) test primitive actions of degree greater than one dividing 441. A simple image is tested via perfect primitive groups. The only possible primitive images have orders 168 and 504, involution classes of sizes 21 and 63, and primitive degrees seven and nine, respectively. The script checks the single involution class and the asserted Sylow subgroups. Symmetric and alternating groups in their natural actions are handled by the exact conjugacy class formula.

   The second loop tests a proper almost simple image. It examines nonabelian simple transitive groups of degrees 3, 7 and 21 and the centralizer of a point stabilizer in the symmetric group fixing that point. Of six actions, only TransitiveGroup(21,33) admits an involution in the required centralizer normalizing the simple group from outside. The script computes group order 2520 and automorphism group order 5040 in this row. The index two rules out the required nontrivial perfect quotient. This small check avoids a separate use of the general theorem on solvability of outer automorphism groups.

## External inputs

The computation takes as input the completeness of the [TransGrp catalogue](https://docs.gap-system.org/pkg/transgrp/doc/manual.pdf) through degree 27 and the [PrimGrp catalogue](https://docs.gap-system.org/pkg/primgrp/doc/chap1_mj.html) in the divisors of 441 under consideration. See also [Hulpke's construction of transitive groups](https://www.sciencedirect.com/science/article/pii/S0747717104001130). The proof relies on these classifications and on the finite group algorithms in GAP. It does not reconstruct either catalogue. New library versions may renumber groups. If an index assertion fails, compare group orders, conjugacy data and the relevant permutation actions before updating the expected table.
