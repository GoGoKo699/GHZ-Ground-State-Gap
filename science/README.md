# The cost of isolating one GHZ phase

Imagine a register with only two favored classical configurations, all zeros and all ones. Penalizing disagreement can place both far below other strings. This leaves a different question. How much extra energy can the opposite **relative phase** cost if the ground state is almost the equal positive superposition?

## Model

Take $`n\ge3`$ data qubits and any finite collection of auxiliary sites of finite dimension. Each term in the time-independent Hermitian Hamiltonian $`H`$ acts on at most $`k`$ sites in total, including any auxiliaries it touches. Connectivity is unrestricted. Individual sites may participate in many terms. A multilevel site counts once, and we state its dimension explicitly.

Let $`E_0\lt E_1\le\cdots\le E_{\max}`$ be the full spectrum with multiplicities. We require a unique ground vector $`|\Omega\rangle`$. Define

```math
\Delta=E_1-E_0,\qquad W=E_{\max}-E_0.
```

The ratio $`\Delta/W`$ is invariant under rescaling energies by a positive factor and shifting their origin. A large penalty anywhere in the Hilbert space contributes to this budget. An excitation of the opposite symmetry counts even when a symmetric preparation path cannot reach it.

Trace out all auxiliary systems to get $`\rho`$ on the data. Use the squared-overlap convention

```math
\begin{aligned}
|G_\pm\rangle&=\frac{|0^n\rangle\pm|1^n\rangle}{\sqrt2},\\
F&=\langle G_+|\rho|G_+\rangle .
\end{aligned}
```

We also write $`|\mathrm{GHZ}_\pm\rangle=|G_\pm\rangle`$. The quantity $`G(n,k,\varepsilon)`$ is the supremum of $`\Delta/W`$ over the Hamiltonians above with $`F\ge1-\varepsilon`$.

## Theorem

For integers $`2\le k\lt n`$ and $`0\lt\varepsilon\le1/8`$,

```math
G(n,k,\varepsilon)=
\Theta\!\left(\varepsilon\frac{k^2}{n^2}\right).
```

Both constants are independent of all three parameters. In particular, the fidelity error may shrink as the system grows. Set $`r=\lfloor(n-1)/k\rfloor`$. The finite upper bound is

```math
G(n,k,\varepsilon)\le
\tanh^2\!\left(\frac{\mathrm{artanh}\sqrt{\varepsilon}}{r}\right).
```

When $`\lceil n/2\rceil\le k\lt n`$ the exact value is $`\varepsilon`$. Below this range we establish the order and leave the optimal coefficient open.

All lower bounds for this fidelity-only theorem use real Hamiltonians with nonpositive off-diagonal entries in the specified basis. Such Hamiltonians are called stoquastic.

## Proof route

1. [Distance bound](bound.md). Low powers of the Hamiltonian cannot connect the endpoints. A Chebyshev polynomial would isolate the ground projector too well if the gap were larger.
2. [One auxiliary qubit](switch.md). One sector favors alignment. The other permits coherent rotation between the two poles. A resolvent calculation gives two low eigenvectors close to the opposite GHZ phases. A bound on the orthogonal complement excludes other low levels.
3. [Two-body interactions](two-body.md). Adding a positive square cancels the controlled pair interaction. A chain of $`O(\log n)`$ levels in a single auxiliary site retains the required matrix elements of the inverse. The high levels enter the width.
4. [Arbitrary locality and equality](locality.md). Whole-block flips extend the qubit switch to every $`k\ge3`$ in the theorem. A separate two-block Hamiltonian uses no auxiliary system and attains the finite bound at and above half the system.

In the switch construction, the weight outside the locked target vector is small, yet a rotation through angle $`\pi`$ has unit endpoint amplitude in magnitude. A window of angles of width proportional to $`1/\sqrt n`$ contributes appreciably. The coupling compensates for this window while keeping the total leakage within budget. For odd size, parity would prevent transfer without a small transverse field.

## Fixing the entire data state

A fidelity constraint leaves the small component orthogonal to GHZ largely free. What if its location and phase are fixed? The [prescribed domain-wall theorem](ground-path.md) places equal positive amplitude at every intermediate position of a wall. The optimal two-site gap fraction for this exact pure data marginal is $`\Theta(\varepsilon/n^3)`$ on even chains of at least four qubits.

The proof first accounts for every multiwall sector of an explicit chain. It then uses the ground equation on strings of zero amplitude to control all competing pair Hamiltonians. This extra restriction explains why the example leaves the two-qubit question below open. The [endpoint calculation](ground-path.md#from-the-gap-to-the-endpoint-defects) also supplies the small rate that controls local dissipative preparation.

## Keeping the vector while changing its energy ordering

The [signed path](signed-path.md) uses the same weighted differences as the positive chain. It alternates their Hamiltonian signs while retaining positive loss rates. The target is now a stationary eigenvector inside the spectrum. An exchange of neighboring differences controls the time before a jump, and a [slow variation of the endpoint phases](signed-path.md#a-direct-lower-bound-for-arbitrary-local-terms) bounds all bounded-range generators from below. The [full preparation proof](https://github.com/GoGoKo699/GHZ-Stabilization-Speed-Limit/blob/f1cfd6f5e287b019da57ef9d68f638bec7415a52/science/positive-wall.md) adds local recycling and removal of unwanted strings. These results use a per-site strength budget and a fixed trace-distance tolerance.

## Energy budgets and interpretation

The same **order** holds if the denominator is the sum of the operator norms of the local terms in a specified realization. Indeed, the width is at most twice that sum. In the switch on $`m`$ logical spins, expanding the collective squares gives $`O(m^2)`$ bounded pair terms with switch control, plus scalar and switch energies of total norm $`O(m^2)`$. Block substitution preserves these norms and adds at most $`m`$ unit penalties. The two-body expansion counts each data pair and each spin–qudit coupling separately and also costs $`O(n^2)`$. The exact equality above uses the width convention.

For fixed locality, an extensive width proportional to $`n`$ therefore allows an optimal absolute gap of order $`\varepsilon/n`$. This is a static spectral statement. A cooling law would additionally require the density of excited states and the dynamics coupling them to a bath. An adiabatic runtime would require the whole path. The construction assumes long-range control, and the qudit realization allows arbitrary operators on a single multilevel site.

**Open question.** With only two-qubit terms, can auxiliary qubits attain the same normalized gap uniformly in $`n`$ and $`\varepsilon`$? Binary encoding of the auxiliary level index changes the number of sites touched by a transition.

[Related results](../references/related-work.md) · [Finite tests](../verification/README.md) · [Study route](../learning/README.md) · [Overview](../README.md)
