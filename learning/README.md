# From graph distance to the GHZ gap

The [30 milestones](MILESTONES.md) organize the science into a single route. A useful starting point is a four-spin example where the full answer fits in a small matrix.

## Four spins with two-site interactions

Take an allowed infidelity of $`1/8`$. Divide the register into the pairs 12 and 34. Call 00 and 11 the two logical values of a pair. The positive GHZ superposition is

```math
|\Phi_+\rangle=(|0000\rangle+|1111\rangle)/\sqrt2 .
```

A flip of either whole pair carries it to

```math
|\Psi_+\rangle=(|0011\rangle+|1100\rangle)/\sqrt2 .
```

Use a diagonal energy of $`1/8`$ if spins 1 and 3 agree, and $`7/8`$ if they disagree. Couple 00 to 11 in each pair with matrix element $`-\sqrt7/16`$. Charge $`1/16`$ for each nonuniform pair, leaving 01 and 10 unchanged by the flips. These are all two-site operations. The matrix on the two plus vectors is

```math
\frac18\begin{pmatrix}1&-\sqrt7\\-\sqrt7&7\end{pmatrix}.
```

It has levels zero and one. Its ground vector has amplitudes $`\sqrt{7/8}`$ and $`\sqrt{1/8}`$, so the fidelity is $`7/8`$. The two paths from the minus combination cancel. That vector stays at $`1/8`$ and its partner stays at $`7/8`$. What about the twelve other basis strings? The [defect-sector calculation](../science/locality.md#equality-at-half-the-system) puts their energies inside the same interval from $`1/8`$ to one. This last check makes the gap fraction $`1/8`$ a statement about the whole register.

## Why no other two-site design can do better

Use Fan Chung's [*Spectral Graph Theory*, revised online edition](https://fanchung.ucsd.edu/research/revised.html), [Chapter 3, Sections 3.1–3.2](https://fanchung.ucsd.edu/research/cb/ch3.pdf). Follow the polynomial argument through Theorem 3.3 on printed page 45. In a graph a low power of the Laplacian cannot move a vector beyond a fixed number of edges. The same polynomial can be almost a projection onto the lowest eigenvector. The tension between these statements bounds distance in terms of the spectrum.

| In the chapter | In the register |
|---|---|
| Two separated vertex sets | Two aligned strings with the same auxiliary vector |
| A power of the Laplacian | A product of local Hamiltonian terms |
| Degree below the distance | Too few terms to touch every differing data site |
| Lowest eigenvector and set volumes | Ground vector and endpoint probabilities |
| First positive and largest eigenvalues | Gap and full width after shifting the ground energy to zero |

The four-spin endpoints differ at four sites. A two-site term has no matrix element between them, so a polynomial of degree one is already useful. The [finite bound](../science/bound.md) at degree one says that the gap fraction cannot exceed the infidelity. It even allows extra systems. At eight spins with the same two-site constraint the first three powers still have zero endpoint matrix element. The permitted degree rises to three and the bound becomes stricter.

## What changes in the quantum argument

The ground amplitudes can be complex and the measured register can be entangled with an auxiliary system. To handle both, [contract the global ground vector](../science/bound.md#turning-the-marginal-into-two-amplitudes) against the target. The resulting auxiliary direction permits a comparison of just two probabilities. The Chebyshev argument bounds their product relative to their complements. Optimizing their possible imbalance then introduces the fidelity.

The chapter supplies the distance method. For attainability one needs a Hamiltonian whose low states span both ends. Read the [endpoint estimates](../science/switch.md#endpoint-estimates) as a comparison of return and transfer amplitudes. The [transfer lemma](../science/switch.md#transfer-lemma) converts the comparison into an energy splitting. Finally the [two-body proof](../science/two-body.md) explains how a multilevel site can mediate the same effect without a controlled spin pair.

[Scientific account](../science/README.md) · [Finite experiments](../verification/README.md) · [Overview](../README.md)
