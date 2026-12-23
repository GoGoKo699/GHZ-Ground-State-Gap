# GHZ ground-state gap

**How far can a Hamiltonian separate a nearly perfect GHZ ground state from its first excitation?**

For exact GHZ states, the plus and minus superpositions have identical reduced states on every proper subset of the qubits. Any Hamiltonian whose terms miss at least one data qubit therefore gives the two phases the same mean energy. Allowing a small infidelity lifts this obstruction. The interaction order determines how much of the available energy range can become a gap.

## Main result

Let $`n\ge3`$ be the number of data qubits. Each term may act on at most $`k`$ sites, including auxiliary sites. Require a unique ground state whose data marginal has squared overlap at least $`1-\varepsilon`$ with $`(|0^n\rangle+|1^n\rangle)/\sqrt2`$. Write $`\Delta`$ for the first excitation gap and $`W`$ for the full spectral width, including all auxiliary levels.

For $`2\le k\lt n`$ and $`0\lt\varepsilon\le1/8`$, the [optimal normalized gap](science/README.md#theorem) satisfies

```math
\boxed{\displaystyle
\sup_H\frac{\Delta}{W}=
\Theta\!\left(\varepsilon\frac{k^2}{n^2}\right)}
```

The constants are uniform. At fixed interaction order and infidelity, the gap fraction falls as the inverse square of the register size. If terms can act on at least half the data qubits, the optimum is exactly $`\varepsilon`$ throughout the stated range.

| Interaction order | Construction | Guarantee |
|---|---|---|
| Two sites | [One auxiliary site with logarithmically many levels](science/two-body.md) | Optimal order |
| Three or more sites | [One auxiliary qubit and repetition blocks](science/locality.md#repetition-blocks) | Optimal order |
| At least half, rounded up | [Two complementary block flips](science/locality.md#equality-at-half-the-system) | Exact optimum without auxiliaries |

The [upper bound](science/bound.md) allows arbitrary finite auxiliary systems. The matching examples use all-to-all connectivity and have nonpositive off-diagonal entries in the chosen basis. Whether two-qubit interactions alone attain the same scaling remains open.

## What if every ground-state amplitude is prescribed?

On an even open chain of $`n\ge4`$ qubits, place the small weight outside the two aligned configurations uniformly on the intermediate strings $`|1^j0^{n-j}\rangle`$. For this [specific near-GHZ state](science/ground-path.md), the optimal two-site gap fraction falls to $`\Theta(\varepsilon/n^3)`$, even allowing arbitrary connectivity and finite auxiliary sites. A chain of qubits attains this order. Its absolute gap is $`\Theta(\varepsilon/n^2)`$ and its full width grows linearly.

The same Hamiltonian lets us compare spectral isolation with preparation. [Local GHZ Stabilization](https://github.com/GoGoKo699/Local-GHZ-Stabilization) proves that the fastest time-independent adjacent-pair jumps annihilating this state, with squared operator norms totaling at most six per bond, need $`\Theta(n^3/\varepsilon)`$ time to reach trace distance $`1/4`$ from every input, without auxiliaries. The [first excitation's endpoint amplitudes](science/ground-path.md#from-the-gap-to-the-endpoint-defects) explain the extra factor of $`n`$.

## Can the same state be prepared faster?

Yes. With a redesigned Hamiltonian and jumps on intervals of up to four sites, the optimal worst-input time is $`\Theta(n/\sqrt{\varepsilon})`$ for sufficiently large even chains. The stationary state has exactly the prescribed amplitudes. The local budget counts Hamiltonian norms plus squared jump norms at each site, with sum at most one. The dynamics use no auxiliaries or feedback.

- [Alternating signs](science/signed-path.md) retain the zero eigenvector and move other levels to both sides of zero. We prove a bound on the time to the first jump for orthogonal path inputs and a direct lower bound for arbitrary bounded-range generators.
- [Local GHZ Stabilization](https://github.com/GoGoKo699/Local-GHZ-Stabilization/blob/a1c3bd19a85dcf0df26ba5bebede6d256f358795/science/interval-jumps.md) shows why widening dark jumps alone still costs at least order $`n^2/\varepsilon`$ with the positive path Hamiltonian.
- [GHZ Stabilization Speed Limit](https://github.com/GoGoKo699/GHZ-Stabilization-Speed-Limit/blob/f1cfd6f5e287b019da57ef9d68f638bec7415a52/science/positive-wall.md) implements the signed path, recycles the jump outputs and proves convergence from every input.

## How the fidelity-only construction works

A [switch qubit](science/switch.md) selects between two spin Hamiltonians. One favors the aligned configurations. The other lets a collective rotation carry one configuration into the other. Weak mixing separates the two GHZ phases while keeping most of the ground state in the aligned sector. For odd register sizes a small transverse field supplies a parity change that the pair interactions cannot produce.

The proofs bound the next energy level and the top of the spectrum even outside the symmetric sector. The gap describes a static Hamiltonian. Cooling and adiabatic preparation times depend on additional physics.

## Reading and reproduction

- [Scientific account](science/README.md) gives the model, theorem, proofs and resource accounting.
- [Learning bridge](learning/README.md) works through a four-spin example and connects operator dynamics and spectral graph theory to the [30 milestones](learning/MILESTONES.md).
- [Related work](references/related-work.md) compares spectral bounds and earlier GHZ constructions, with a [bibliography](references/references.bib).
- [Verification](verification/README.md) explains the finite tests and numerical tolerances. [Reader guide](llms.txt) maps questions to the files that answer them.

Run from the repository root with Python 3.12 and NumPy installed.

```bash
OPENBLAS_NUM_THREADS=1 python3 verification/verify.py
OPENBLAS_NUM_THREADS=1 python3 verification/check_ground_path.py
OPENBLAS_NUM_THREADS=1 python3 verification/check_signed_path.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
