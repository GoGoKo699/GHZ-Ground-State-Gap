# Energy gaps and the time to prepare a GHZ state

A Hamiltonian can favor one coherent superposition over its competitors. Preparing that superposition from an unknown input also requires a way to remove unwanted population. The [30 milestones](MILESTONES.md) connect these questions through a four-spin design and a six-spin chain.

## From an energy measurement to a preparation experiment

The educational anchor shared with [Local GHZ Stabilization](https://github.com/GoGoKo699/Local-GHZ-Stabilization) and [GHZ Stabilization Speed Limit](https://github.com/GoGoKo699/GHZ-Stabilization-Speed-Limit) is Ángel Rivas and Susana F. Huelga, *Open Quantum Systems: An Introduction* (2012). Section numbers refer to [arXiv:1104.5242v2](https://arxiv.org/abs/1104.5242v2).

- **Sections 2.1–2.3** introduce operator norms and time evolution. Shift the lowest energy to zero. The norm of the resulting positive Hamiltonian is its full width $`W`$. The first positive energy $`\Delta`$ sets the angular frequency of a coherence between the ground and first excited states in units with $`\hbar=1`$. An initial energy eigenstate keeps its population under this unitary evolution.
- **Sections 4.2–4.3, Theorem 4.4** give contraction under quantum channels. Tracing out auxiliaries gives the data state used for the GHZ fidelity. The energy width still includes every auxiliary level. To measure convergence to a stationary state, use half the trace norm of the difference of the two states.
- **Section 5.2, Theorem 5.1, Eq. (46)** adds dissipative terms to the Hamiltonian commutator. Writing $`L_k=\sqrt{\gamma_k}V_k`$ absorbs a rate into the jump. If every jump annihilates the ground vector, its projector is stationary. The time to approach it depends on how the jumps act on excitations.

The [spectral optimization](../science/README.md) asks how much of the width can separate the first two levels. The examples below show why specifying more about the ground vector changes that answer.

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

## Why the four-spin ratio is optimal

The graph argument comes from Fan Chung's [*Spectral Graph Theory*, revised online edition](https://fanchung.ucsd.edu/research/revised.html), [Chapter 3, Sections 3.1–3.2](https://fanchung.ucsd.edu/research/cb/ch3.pdf). Follow the polynomial argument through Theorem 3.3 on printed page 45. In a graph a low power of the Laplacian cannot move a vector beyond a fixed number of edges. The same polynomial can be almost a projection onto the lowest eigenvector. The tension between these statements bounds distance in terms of the spectrum.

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

## What fixing the whole state costs

Keep two-site terms and prescribe a pure data vector on an even chain of $`n\ge4`$ qubits, with $`0\lt\varepsilon\le1/8`$. The allowed strings have $`j`$ initial ones followed by zeros, with $`0\le j\le n`$. Their amplitudes are proportional to $`(1,a,\ldots,a,1)`$, where $`a^2=2\varepsilon/[(n-1)(1-\varepsilon)]`$. A wall moves along this path one step at a time in the [chain construction](../science/ground-path.md).

For six qubits and $`a=1/5`$, the seven squared amplitudes sum to $`2+5/25=11/5`$ before normalization. The GHZ fidelity is $`10/11`$. The first excitation costs about $`0.01304`$, while the width is $`16.08`$. The path determines the first number. Counting sectors with several walls determines the second.

The [prescribed-state proof](../science/ground-path.md#upper-bound-for-arbitrary-pairs) multiplies the amplitudes by a factor that varies slowly from $`+1`$ to $`-1`$ along the path. Reflection symmetry makes the resulting trial vector orthogonal to the ground state. The ground equation on strings outside the path bounds the energy cost of this change. Even with arbitrary connectivity the optimal ratio has order $`\varepsilon/n^3`$. With only the GHZ fidelity prescribed, the two-site optimum allowing finite auxiliary systems has order $`\varepsilon/n^2`$.

## How a jump sees the first excitation

Hold the chain Hamiltonian fixed. An interior pair of the target has support on all three locally allowed patterns, 00, 10 and 11. Any pair jump that kills the target must vanish on all three. Only the end pairs can detect a state on this path. For a normalized first excitation with components $`v_j`$, its left endpoint equation reads

```math
a(a v_0-v_1)=\Delta v_0.
```

The [left reset](../science/ground-path.md#from-the-gap-to-the-endpoint-defects) probes $`a v_0-v_1`$, so its rate is $`\Delta^2|v_0|^2/a^2`$. The other end gives the reflected expression. Together their rate is of order $`\Delta/n`$. [Local GHZ Stabilization](https://github.com/GoGoKo699/Local-GHZ-Stabilization/blob/a15c953d2ca13cda14655495a5383981adda5edf/science/boundary-mixing.md) proves the corresponding time bound for the full evolution. With fixed adjacent-pair jumps annihilating the target, squared norms summing to at most six per bond and no auxiliaries, the fastest worst-input mixing to trace distance $`1/4`$ takes order $`n^3/\varepsilon`$. The inverse absolute energy gap has order $`n^2/\varepsilon`$.

## Why the signs matter

Return to Rivas and Huelga §5.2, Eq. (46). Group the Hamiltonian and anticommutator terms into $`A\rho+\rho A^\dagger`$. The remaining jump terms add positive contributions. For an initial pure path vector $`x`$, the first part alone gives $`|e^{sA}x\rangle\langle e^{sA}x|`$. Its trace is the probability that no jump has yet occurred.

Take three consecutive weighted amplitudes $`(1,0.9,0.6)`$. Their differences are $`(0.1,0.3)`$. Reflect the middle entry about the average of its neighbors, giving $`0.7`$ and reversing the differences. This is the [row exchange](../science/signed-path.md#exchanging-two-neighboring-differences). Opposite Hamiltonian signs turn this exchange into a commutator that controls slowly varying errors. Equal signs leave the slowest mode of the positive chain intact.

For the six-spin example the [squared survival](../verification/README.md#signed-path) drops from about 0.901 to 0.000233 at the same working time for the worst orthogonal path input. To conclude preparation, follow the [return of the jumped population](https://github.com/GoGoKo699/GHZ-Stabilization-Speed-Limit/blob/f1cfd6f5e287b019da57ef9d68f638bec7415a52/science/positive-wall.md) and apply the trace-distance contraction from §4.3. The target no longer has to be a ground state.

[Scientific account](../science/README.md) · [Finite experiments](../verification/README.md) · [Overview](../README.md)
