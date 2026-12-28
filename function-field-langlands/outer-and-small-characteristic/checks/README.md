# Finite calculations

[Proof guide](../README.md) · [All characteristics](../N222.pdf)

Run the scripts in this directory with Python 3, NumPy and SymPy. Each program tests a finite calculation appearing in the indicated note. The arguments identifying those calculations with the relevant spectral terms are in the papers.

| Note | Calculation | Files |
| --- | --- | --- |
| [O089](../O089-E6-all-normal.md) · [N116](../N116-outer-E6-all-frequencies.md) | Diagram-fixed Weyl group of E₆ | [Relative roots](e6_three_relative.py) · [Determinants](check_outer_E6_frequency.py) |
| [N141](../N141-principal-coadjoint-integral.md) · [P210](../P210-exceptional-positive-table.md) | Integral root strings and positive centralizers | [Gradings](coadjoint_grades.py) · [Centralizers](positive_center.py) |
| [N184](../N184-split-E6-E7-cyclic-frequencies.md) | Relative Weyl frequencies for split exceptional groups | [Via R296](split_excep_frequency.py) · [Independent calculation](check_split_exceptional_freq_all.py) · [Table](check_split_exceptional_freq_all.json) |
| [N217](../N217-exceptional-return-lattice-check.md) | Integral root data for nonelliptic vanishing | [Script](check_n217.py) · [Table](check_n217.json) |
| [N241](../N241-tests-of-auxiliary-torus.md) | Auxiliary tori and the lattice calculation used with N238 | [Script](check_n238.py) · [Table](check_n238.json) |
| [P269](../P269-centralizer-exponents-and-prime-towers.md) · [P302](../P302-E6-comparison-audit.md) | Centralizers and outer E₆ | [Exponents](centralizer_exponents.py) · [Outer E₆](P302-check-E6.py) |

The three scripts with linked tables write the corresponding JSON files beside the script. The first N184 calculation loads the [R296 program](../../notes/root/R296-relative-determinants.py) from this repository. Keep the folder structure when running it.
