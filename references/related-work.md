# Related work

The [gap problem](../science/README.md) charges the full spectral width $`W`$,
including the energies of auxiliary systems and states outside the symmetric
spin sector. The ground state must be unique on this same space. The main
advance is attaining the joint dependence on the infidelity,
interaction order and number of data qubits. The polynomial method behind
the upper bound has substantial precedent.

## What constrains the gap?

**Local indistinguishability.** [Haselgrove, Nielsen and Osborne](https://arxiv.org/pdf/quant-ph/0308083),
Theorem 1 and the example following Eq. (17), relate the energy spectrum
to states with the same accessible reduced density matrices. Their GHZ
example gives $`\Delta/W\le 2\varepsilon`$ in our squared-overlap convention.
[Siu](https://arxiv.org/pdf/quant-ph/0409024), Eqs. (10)–(11) and the proof
of Claim 2, explains the obstruction for arbitrary interactions missing
at least one data spin, including the exact case with auxiliaries. An
incoherent mixture of the two endpoints then has the same energy as the
ideal cat. A single comparison of mean energies loses the distance between
the endpoints.

**Fluctuations and cuts.** [Kuwahara et al.](https://arxiv.org/pdf/1502.05330),
Eqs. (4) and (8), bound the gap times the variance of a sum of local
observables under a per-site interaction budget. Magnetization has variance
of order $`n^2`$ in a high-fidelity GHZ state even as the infidelity goes
to zero. This test alone cannot track the vanishing leakage.
[Dakić and Radonjić](https://arxiv.org/pdf/1606.07712), Eq. (6), bound
the gap by the probability near a separating cut times an energy scale
set by the number and strength of terms.

[Crosson and Bowen](https://arxiv.org/pdf/1703.10133v2#page=10),
Eqs. (53)–(56), apply a cut argument directly to a near-GHZ state.
If the probability outside the two aligned configurations is $`\eta`$
and both endpoint masses stay bounded below, then as $`n/k`$ grows one can
choose order $`n/k`$ disjoint Hamming boundaries away from the endpoints.
The smallest boundary mass gives a normalized gap bound of
$`O(\eta k/n)`$. Here $`\eta\le\varepsilon`$ follows from the squared overlap.
This comparison uses the boundary mass in their argument and avoids
identifying different error conventions.

**Distances and polynomials.** [Chung, Faber and Manteuffel](https://doi.org/10.1137/S0895480191217776)
bound graph diameter using Laplacian eigenvalues. In
[Chung's revised Chapter 3](https://fanchung.ucsd.edu/research/cb/ch3.pdf#page=5),
§3.2, Theorem 3.3, the two-set argument uses the same normalized Chebyshev
polynomial and the ratio of endpoint masses to complementary masses that
appear here. [Bausch and Crosson](https://arxiv.org/pdf/1609.08571),
Theorems 8 and 10, give the inverse-square clock-length restriction for
tridiagonal Hamiltonians and a distance bound for general Hermitian
matrices. Section 6.3 defines distance through powers with vanishing
matrix elements.

Connecting the aligned configurations takes at least
$`\lceil n/k\rceil`$ factors of the Hamiltonian, regardless of the auxiliary
space. Retaining both
endpoint amplitudes and optimizing their imbalance at fixed GHZ fidelity
gives the explicit infidelity dependence. Realizing the resulting order
with local interactions also requires bounding the width and excluding
lower excitations in every other sector.

## Which constructions come close?

**Complementary flips.** [Facchi et al.](https://doi.org/10.1103/PhysRevLett.107.260502)
identify the threshold $`\lceil n/2\rceil`$ for a nondegenerate exact GHZ
eigenstate. The [published article](https://home.ba.infn.it/~facchi/papers/101%20ghz.pdf#page=3),
Eqs. (21)–(29), adds two complementary spin flips of opposite sign to
an Ising ring. The exact GHZ state is the first excitation for small
nonzero coupling. Their ground state provides a useful approximate
benchmark after a local phase flip.

In the sector containing the opposite GHZ phase, subtracting the common
Ising ground energy gives diagonal entries 0 and 4 with off-diagonal
magnitude $`2|\lambda|`$. Put $`s=\sqrt{1+\lambda^2}`$. Diagonalizing this
block gives infidelity $`(1-1/s)/2`$ and gap $`2(s-1)`$.
The ring has width of order $`n`$, and the perturbation has norm at most
$`2|\lambda|`$. Thus the normalized gap scales as
$`\Theta(\varepsilon/n)`$ for small $`\varepsilon`$. Our two-block
construction retains the complementary flips, changes their action on
nonuniform blocks, and places every unwanted level inside the chosen
energy interval. This permits the exact ratio $`\varepsilon`$ in that
locality range.

**Adiabatic preparation.** [Rai et al.](https://arxiv.org/abs/2409.15433),
Fig. 4 and Supplemental Sec. V.2, optimize the path in a symmetry sector.
The full ground space at the GHZ point is twofold degenerate.
[Qian and Love](https://arxiv.org/abs/2607.16857), Sec. IV.1, Eq. (37),
include a product flipping all data qubits in the target Hamiltonian.
These methods address the energy levels relevant along a preparation
path. Here even an excitation inaccessible by a symmetry-preserving
drive counts toward the gap, and every term must obey $`k\lt n`$.

For smaller interaction orders, the [switch construction](../science/switch.md)
couples the aligned states through a collective-spin Hamiltonian.
The [two-body variant](../science/two-body.md) replaces the controlled
quadratic term with one auxiliary system of logarithmically many levels.
An all-qubit two-body realization at the same scale remains open.

## Prescribing the small component

[Bausch and Crosson](https://arxiv.org/pdf/1609.08571), Lemma 4, show how to give a path clock any strictly positive distribution of ground-state probabilities. [Local GHZ Stabilization](https://github.com/GoGoKo699/Local-GHZ-Stabilization/blob/46c58b08d43d389a761b47038405a90838376c1c/science/model.md) implements motion of one wall using adjacent qubit terms. Its original target has alternating zero amplitudes and is a zero mode of a hopping operator with negative levels.

The [prescribed-state problem](../science/ground-path.md) requires a unique ground state in the entire spin space. It charges every sector in the width. The upper bound on the gap fraction applies even when competing Hamiltonians couple the wall path to other strings. The proof uses the zero amplitudes on these strings, which a fidelity constraint alone cannot supply.

[Rivas and Huelga](https://arxiv.org/abs/1104.5242v2), Sections 2, 4 and 5, give the operator and semigroup background for comparing the static and dynamical questions. The [companion mixing theorem](https://github.com/GoGoKo699/Local-GHZ-Stabilization/blob/a15c953d2ca13cda14655495a5383981adda5edf/science/boundary-mixing.md) optimizes the time for the indicated chain with dark pair jumps. Its converse depends on the local supports as well as the spectrum.

## Changing the Hamiltonian for preparation

The [general preparation lower bound](https://github.com/GoGoKo699/GHZ-Stabilization-Speed-Limit/blob/9bc4349a39ea47d2e0a75b4f4f3a992f807e0fe8/science/speed-limit.md) applies even when the profile of the small component is unspecified. Here the [signed path](../science/signed-path.md) gives a direct converse for the prescribed state and proves the finite-time contraction used in the [local reservoir](https://github.com/GoGoKo699/GHZ-Stabilization-Speed-Limit/blob/f1cfd6f5e287b019da57ef9d68f638bec7415a52/science/positive-wall.md). The [fixed positive chain](https://github.com/GoGoKo699/Local-GHZ-Stabilization/blob/f986230ee1bf046e4085e5c0ddca48406f694749/science/boundary-mixing.md) and its [extension to interval jumps](https://github.com/GoGoKo699/Local-GHZ-Stabilization/blob/a1c3bd19a85dcf0df26ba5bebede6d256f358795/science/interval-jumps.md) retain a different constraint on the Hamiltonian.

[Bibliography](references.bib) · [Main result](../README.md)
