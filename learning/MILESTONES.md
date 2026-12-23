# Thirty milestones for the GHZ gap

The first ten milestones connect individual spin flips, energy measurements and quantum channels to a spectral question. The next twenty trace a universal bound and constructions that match it, then ask what changes when the entire data vector is prescribed. The final comparison separates energy costs from preparation times.

The [reading bridge](README.md) translates the educational anchor, Rivas and Huelga’s *Open Quantum Systems: An Introduction* ([RH, arXiv:1104.5242v2](https://arxiv.org/abs/1104.5242v2)), to the register and its dynamics. Fan Chung’s revised [Spectral Graph Theory, Chapter 3](https://fanchung.ucsd.edu/research/cb/ch3.pdf) supplies the graph method used in the static bound.

## Background and preliminaries

### M01 · What distinguishes the two GHZ phases?

Start with the aligned strings. Their sum and difference give identical computational-basis statistics, but opposite signs of coherence. A ground-state selection mechanism must distinguish them. [Model](../science/README.md#model)

### M02 · What can one interaction see?

From M01, trace out any single data spin. The cross terms vanish, so an interaction missing that spin assigns the same mean energy to both phases. [Local indistinguishability](../references/related-work.md#what-constrains-the-gap)

### M03 · Why divide the gap by the width?

From M02, compare a Hamiltonian with a positive multiple of itself. Both have the same ground state. The gap and full energy range scale together. Their ratio is unchanged even though the associated oscillation frequencies change. [RH §§2.1–2.3](README.md#from-an-energy-measurement-to-a-preparation-experiment) · [Model](../science/README.md#model)

### M04 · Where is fidelity measured?

From M01 and M03, distinguish the data state obtained by tracing out the auxiliary system from the full Hamiltonian whose spectrum sets the energy budget. A mixed data state may arise from entanglement with an auxiliary system. Prescribing a pure data state forces the full ground vector to factor. [RH §§4.2–4.3](README.md#from-an-energy-measurement-to-a-preparation-experiment) · [Marginal fidelity](../science/bound.md#turning-the-marginal-into-two-amplitudes)

### M05 · How far can a matrix power reach?

From M02, follow products of interactions. A product can touch only the union of their supports. Compare this with counting steps along a graph in [Chung §3.1](https://fanchung.ucsd.edu/research/cb/ch3.pdf#page=1) and the [moment identities](../science/bound.md#turning-the-marginal-into-two-amplitudes).

### M06 · What can a polynomial separate?

From M03 and M05, apply a polynomial to each eigenvalue. Fixing its value at the ground energy and suppressing it across the excited interval approximates a projector, while degree limits its reach. [Chung §3.2](https://fanchung.ucsd.edu/research/cb/ch3.pdf#page=3) · [Filter](../science/bound.md#a-polynomial-that-isolates-the-ground-level)

### M07 · What does a collective rotation do?

From M01 and M02, factor a rotation into single-spin rotations. The return amplitude multiplies cosines, while transfer between opposite strings multiplies sines. These powers locate the angles that matter for many spins. [Rotations](../science/switch.md#rotations-between-the-endpoints)

### M08 · How can a third sector alter two energies?

From M03 and M07, eliminate amplitudes outside a chosen pair of states. The inverse of the shifted complementary block, called its resolvent, records both return and transfer. [Transfer lemma](../science/switch.md#transfer-lemma)

### M09 · Why inspect states outside the symmetric sector?

From M04 and M08, consider an additional state decoupled from the pair. A low energy can reduce the first gap, and a high energy can enlarge the width. Both effects survive perfect symmetry of the desired eigenvectors. [Full-space check](../science/switch.md#excluding-low-levels-elsewhere)

### M10 · What would settle the optimization?

Combine M06, M08 and M09. A distance argument can rule out large gaps, while a construction must exhibit a unique ground state, adequate marginal fidelity and a matching ratio in the entire space. For a preparation claim one must also specify a generator and prove convergence from arbitrary inputs. [RH §5.2](README.md#from-an-energy-measurement-to-a-preparation-experiment) · [Scientific overview](../science/README.md)

## Narrative and innovation

### M11 · How does the marginal select two endpoints?

From M04 and M10, contract the ground vector with the target GHZ phase. The resulting auxiliary direction is common to both endpoints. This lets one fidelity constraint control two full-space amplitudes. [Endpoint choice](../science/bound.md#turning-the-marginal-into-two-amplitudes)

### M12 · Which powers must vanish between them?

From M05 and M11, count how many interactions are needed to touch all data spins. For eight spins and two-site terms, even the third power misses a spin in every product, regardless of auxiliary dimension. [Moment argument](../science/bound.md#turning-the-marginal-into-two-amplitudes)

### M13 · Why can a filter that works too well be impossible?

From M06 and M12, the ground contribution must cancel against the excited contribution in a vanishing matrix element. A Chebyshev filter that suppresses the latter too strongly would prevent cancellation. [Chung, Theorem 3.3](https://fanchung.ucsd.edu/research/cb/ch3.pdf#page=5) · [Cancellation](../science/bound.md#a-polynomial-that-isolates-the-ground-level)

### M14 · Can unequal endpoint weights evade the bound?

From M11 and M13, vary the sum of the two probabilities while respecting fidelity. Monotonicity in the high-fidelity range gives the strongest permissible cancellation without assuming a symmetric ground state. [Imbalance](../science/bound.md#the-worst-imbalance)

### M15 · What scale must a construction reach?

From M14, translate polynomial degree into the ratio of data size to interaction order. The normalized gap is at most proportional to the infidelity times the square of the fraction of sites a term can touch. [Finite bound](../science/bound.md#a-finite-bound) · [Scaling](../science/bound.md#the-worst-imbalance)

### M16 · How can one auxiliary qubit connect the endpoints?

From M08 and M15, let one qubit select between a lock that favors aligned strings and a second sector that supports collective motion. Conditioning a pair interaction on this qubit costs three sites. [Two sectors](../science/switch.md#the-two-sectors)

### M17 · Why is the transfer amplitude appreciable?

From M07 and M16, examine the resolvent integral near a half turn for even size. Its contributing angular window shrinks as the inverse square root of spin count, just as the return window does near zero. [Endpoint estimates](../science/switch.md#endpoint-estimates)

### M18 · What fails with an odd number of spins?

From M17, pair flips preserve weight parity, separating the endpoints for odd size. A weak single-spin field supplies a parity change, and the one-insertion integral recovers the same scale. [Odd-size correction](../science/switch.md#why-the-small-field-matters-for-odd-size)

### M19 · Can another excitation undercut the pair?

From M09 and M16, remove only the two locked endpoints. A positive lower bound on the remaining block and eigenvalue interlacing hold the third level above both candidate roots. [Excluding other levels](../science/switch.md#excluding-low-levels-elsewhere)

### M20 · Why does transfer survive the other lock states?

From M17–M19, eliminate those states and bound the resulting positive correction. Its diagonal entries control its off-diagonal error, preserving the transfer needed to split the phases. [Resolvent correction](../science/switch.md#excluding-low-levels-elsewhere)

### M21 · Which phase lies lower?

From M20, global flip symmetry fixes the sum and difference eigenvectors of the endpoint matrix. Positive transfer separates the two scalar root equations, lowering the plus phase. [Low eigenvalues](../science/switch.md#the-two-low-eigenvalues)

### M22 · How does the coupling respect the fidelity budget?

From M19 and M21, the derivative of the resolvent controls the weight outside the locked endpoints. The chosen coupling balances this leakage against the splitting, while middle-weight states fix the width scale. [Fidelity and width](../science/switch.md#the-two-low-eigenvalues)

### M23 · How can pair interactions replace the controlled pair?

From M16 and M22, expand the positive square involving a shift on auxiliary levels. The conditional quadratic spin term cancels, leaving a common pair interaction and single-spin couplings to one qudit. [Cancellation](../science/two-body.md#an-exact-cancellation)

### M24 · Why do logarithmically many levels suffice?

From M23, propagate trial amplitudes down the auxiliary chain to cancel adjacent squares. Geometric decay controls the terminal cost, and a commutator estimate bounds the remaining rotation energy. [Variational comparison](../science/two-body.md#what-the-lock-sees)

### M25 · Does the new auxiliary system preserve the gap?

From M20, M22 and M24, bound the inverse compressed to the first auxiliary level. Its transfer entry survives, and the highest levels still fit the quadratic width budget. The auxiliary dimension grows with system size. [Two-body conclusion](../science/two-body.md#from-the-comparison-to-the-spectral-gap)

### M26 · How does larger interaction order help?

From M09, M15 and M22, group spins into repetition blocks. Two whole-block flips and one switch must fit in a term. Whole-block flips preserve each spin’s difference from its block representative, so a penalty can shift unwanted copies of the spectrum while keeping the total width controlled. [Repetition blocks](../science/locality.md#repetition-blocks)

### M27 · When can the design achieve exact equality?

From M14 and M26, split the system into two blocks once each fits in a term. Restricting each flip to uniform strings keeps all defect levels within unit width and achieves the degree-one bound. Compare the [four-spin example](README.md#four-spins-with-two-site-interactions) with the [two-block spectrum](../science/locality.md#equality-at-half-the-system).

### M28 · Why does one wall give the gap but many walls set the width?

From M03, M04 and M09, fix the data amplitudes proportional to $`(1,a,\ldots,a,1)`$ on the ordered strings of an even chain. Identify the ground vector as spanning the kernel of a weighted difference matrix. Explain how counting an odd number of ordered walls gives sums of distinct one-wall energies plus a reverse-wall penalty. Check the [six-qubit example](README.md#what-fixing-the-whole-state-costs) against the [full spectrum](../science/ground-path.md#full-spectrum).

### M29 · Can arbitrary pairs improve the prescribed-state scaling?

From M04, M15 and M28, interpolate slowly between opposite endpoint signs to produce a low-energy orthogonal trial vector. Explain why ground equations outside the path constrain the active single flips, and why testing disjoint pairs together charges their coefficients to the full width. This bounds even Hamiltonians that do not preserve the path. Compare the role of the endpoint plateaus in the [direct preparation lower bound](../science/signed-path.md#a-slowly-changing-relative-phase). [Prescribed-state bound](../science/ground-path.md#upper-bound-for-arbitrary-pairs)

### M30 · What is optimal, and under which resources?

Join M10, M25 and M26–M29. Distinguish the fidelity-only two-site optimum with a growing auxiliary qudit from the smaller optimum at a prescribed pure profile. The all-qubit two-site question for the broader task remains open. For the fixed chain, use the endpoint equation to explain why an allowed reset sees the first excitation at a rate smaller by order $`n`$ than the absolute energy gap. Then exchange two neighboring differences and explain how alternating signs control survival while leaving the target unchanged. Identify which population still needs recycling before one can conclude worst-input convergence. [RH §5.2 and the signed path](README.md#why-the-signs-matter) · [Decay proof](../science/signed-path.md#controlling-transient-behavior) · [Theorem and scope](../science/README.md) · [RH §5.2 and endpoint loss](README.md#how-a-jump-sees-the-first-excitation) · [Finite checks](../verification/README.md) · [Closest work](../references/related-work.md)

[Reading bridge](README.md) · [Project overview](../README.md)
