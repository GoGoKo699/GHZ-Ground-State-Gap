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

## How the construction works

A [switch qubit](science/switch.md) selects between two spin Hamiltonians. One favors the aligned configurations. The other lets a collective rotation carry one configuration into the other. Weak mixing separates the two GHZ phases while keeping most of the ground state in the aligned sector. For odd register sizes a small transverse field supplies a parity change that the pair interactions cannot produce.

The proofs bound the next energy level and the top of the spectrum even outside the symmetric sector. The gap describes a static Hamiltonian. Cooling and adiabatic preparation times depend on additional physics.

## Reading and reproduction

- [Scientific account](science/README.md) gives the model, theorem, proofs and resource accounting.
- [Learning bridge](learning/README.md) works through a four-spin example and connects spectral graph theory to the [30 milestones](learning/MILESTONES.md).
- [Related work](references/related-work.md) compares spectral bounds and earlier GHZ constructions, with a [bibliography](references/references.bib).
- [Verification](verification/README.md) explains the finite tests and numerical tolerances. [Reader guide](llms.txt) maps questions to the files that answer them.

Run from the repository root with Python 3.12 and NumPy installed.

```bash
OPENBLAS_NUM_THREADS=1 python3 verification/verify.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
