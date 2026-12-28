# Arthur multiplicities over global function fields

## A reader’s guide to the Chinese manuscript

[Combined PDF](Arthur-complete.pdf) · [Searchable index](Arthur-index.html) · [Quaternionic examples](Arthur-quaternion.pdf)

These four volumes present proofs for a proposed discrete multiplicity formula over a global function field. An AI system wrote the manuscript. The proofs and their use of the cited literature require independent review.

Let $F$ be the function field of a smooth projective geometrically connected curve over a finite field. The group $G$ is split, connected and reductive. The statement includes its coherent global inner forms $J$ and allows a disconnected center. The characteristic exceeds a bound depending on the root datum, including its central lattice. See [Volume I, (158.1)](Arthur-complete.pdf#page=539). Fix a cocompact central lattice and a compatible central character. The spectrum under consideration includes both cuspidal and residual representations.

For each coefficient prime $\ell\ne p$, the manuscript distinguishes the dimensions of the generalized eigenspaces of the excursion algebra. A global parameter is taken up to simultaneous conjugacy. Several such parameters can give the same family of unramified Hecke eigenvalues. With the notation of Volume I, the claimed multiplicity at the strict parameter associated to an elliptic Arthur parameter $\psi$ is


$$
m_{J,b_\psi,\ell}(\pi)=
\dim\operatorname{Hom}_{S_\psi^+}
  \left(\epsilon_\psi\circ\kappa,\bigotimes'_v \mathcal M_{\psi_v,\pi_v}\right).
$$


The local multiplicity spaces can have dimension greater than one. The ordinary multiplicity is the sum over the global parameter classes. General outer forms in sufficiently large characteristic are treated in [N140](outer-and-small-characteristic/N140.pdf), separately from the four volumes. For arbitrary positive characteristic see the [separate proof](outer-and-small-characteristic/N222.pdf), its hypotheses in [N222](outer-and-small-characteristic/N222-general-strict-Arthur-formula.md) §3 and the [guide to the extension](outer-and-small-characteristic/).

### Reading order

Start with the [two formulas in Chapter 1](Arthur-complete.pdf#page=25) and the [final deduction in Chapter 159](Arthur-complete.pdf#page=540) of [Volume I](Arthur-I.pdf). Chapter 4 defines the local spaces by vanishing cycles. [Chapter 16](Arthur-complete.pdf#page=127) expands the comparison to include unitary self-intertwining terms for proper Levi subgroups. Chapters 17–74 use a coefficient prime chosen for a finite set of tests. Chapters 76–79 identify the local labels and prove positivity. Chapters 80–129 rule out discrete contributions from nonelliptic parameters. Chapters 130–154 establish the comparison at a prescribed coefficient prime. In particular, [(146.1)](Arthur-complete.pdf#page=515) and [(148.3)](Arthur-complete.pdf#page=520) address the traces of certain self-twists that are invisible to the unramified Hecke eigenvalues alone.

- [Volume II](Arthur-II.pdf) treats the local representations, restriction, equivariance and the normalization of the self-intertwining operators.
- [Volume III](Arthur-III.pdf) treats the spectral geometry and arithmetic parameters. Chapters 69–82 contain an argument for general coefficient characteristic that deserves particularly close review. The sections numbered G1 through G19 belong to this volume.
- [Volume IV](Arthur-IV.pdf) treats geometric comparison, endoscopic transfer and the automorphic traces. Its lettered chapter numbers are independent of the numbering in Volume III.

### A direct check in rank one

The appendix to Volume I computes a family of multiplicities for the norm-one groups of quaternion algebras over $\mathbb F_q(t)$, for odd $q$. The inner form varies with the number $2r$ of ramified places. At each such place one member occurs twice in the restriction from the multiplicative group of the algebra. The global group of self-twists has four elements. All three nonidentity traces vanish, giving multiplicity $2^{2r-2}$. Sections 1–5 give the direct calculation. Only the final section invokes the proposed general formula for comparison in its stated range.

The [Chinese proof guide](PROOF-GUIDE.md) records the order of the arguments and corrections to earlier research notes. The [chapter files](source/) and [finite calculations](checks/) accompany the volumes. Reproducing those finite tables does not verify the theoretical reductions.
