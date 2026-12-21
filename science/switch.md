# A three-body Hamiltonian with one auxiliary qubit

One value of the auxiliary qubit favors the two fully aligned spin configurations. The other allows a collective rotation to connect them. The key quantitative fact is that the amplitude to reach the opposite endpoint through this second sector has the same order as the amplitude to return. The two GHZ phases therefore acquire different energies even when the population outside the aligned sector is small.

For $`n\ge 3`$ and $`0\lt\varepsilon\le 1/8`$, fix $`0\lt\alpha\le 10^{-4}`$ independently of both parameters. The construction gives a unique ground state with squared GHZ overlap at least $`1-\varepsilon`$ after tracing out the auxiliary qubit. Its first excitation gap is $`\Theta(\varepsilon)`$ and its full spectral width is $`\Theta(n^2)`$. The constants below are conservative.

## The two sectors

Write $`X,Y,Z`$ for the sums of the corresponding Pauli matrices divided by two, and put $`j=n/2`$ and $`J^2=X^2+Y^2+Z^2`$. Define the lock Hamiltonian $`D`$ and the auxiliary sector (the bus) $`A`$ by

```math
\begin{aligned}
D &= j^2 I-Z^2,\\
A &= [1+j(j+1)]I\\
  &\quad -X^2-Z^2-X/n.
\end{aligned}
```

Order the auxiliary basis with the lock first and the bus second. Take $`g\gt 0`$ and

```math
H=\begin{pmatrix}D&-gI\\-gI&A\end{pmatrix},
\qquad g^2=\alpha\varepsilon\sqrt n .
```

Conditioning a pair term on one auxiliary qubit uses at most three sites. In the computational basis all off-diagonal entries are nonpositive, so the Hamiltonian is stoquastic. Both sectors commute with the simultaneous bit flip on all data qubits.

At Hamming weight $`w`$, the lock energy is $`w(n-w)`$. Only $`|a\rangle=|0^n\rangle`$ and $`|b\rangle=|1^n\rangle`$ have zero energy. Every other lock state costs at least $`n-1`$. In the bus, set

```math
\begin{aligned}
K &= j(j+1)I-J^2,\\
A_0 &= I+Y^2+K,\qquad T_0=X/n.
\end{aligned}
```

The total spin is at most $`j`$, so $`K\ge 0`$. It vanishes on the permutation-symmetric subspace. Thus $`A=A_0-T_0\ge I/2`$ on the full space, since $`\|T_0\|=1/2`$. The norm of $`A`$ is $`O(n^2)`$.

## Endpoint estimates

For $`-1\le E\le 0`$, let $`R_A(E)=(A-EI)^{-1}`$. We will show

```math
\begin{aligned}
\langle a|R_A(E)|a\rangle &\le 11/\sqrt n,\\
\langle a|R_A(E)|b\rangle &\ge 1/(500\sqrt n).
\end{aligned}
```

The other diagonal entry equals the first by bit-flip symmetry. Set $`u=\sqrt{1-E}`$ and $`R=(A_0-EI)^{-1}`$. As quadratic forms, $`R_A(E)\le 2R`$ since $`A_0-EI\ge I`$. We also need an entrywise lower bound. The stoquastic form of $`A_0`$ implies that $`R`$ is entrywise nonnegative. In fact, adding a sufficiently large scalar to the diagonal of $`-A_0`$ makes it entrywise nonnegative. Its exponential at positive time has nonnegative entries even after undoing this shift. The inverse is the integral of $`e^{Et}e^{-tA_0}`$ over positive times. Since $`T_0`$ is entrywise nonnegative and $`\|RT_0\|\le 1/2`$, the expansion

```math
R_A(E)=R+RT_0R+RT_0RT_0R+\cdots
```

bounds each entry from below by the corresponding entry of either of the first two terms.

### Rotations between the endpoints

Both endpoints and their collective rotations lie in the symmetric subspace. There $`R=(u^2 I+Y^2)^{-1}`$ has the Fourier representation

```math
R=\frac{1}{2u}\int_{\mathbb R}
e^{-u|t|}e^{-itY}\,dt .
```

This follows by integrating on each eigenspace of $`Y`$. The rotation factors into single-spin rotations. Its diagonal amplitude at $`a`$ is $`\cos^n(t/2)`$, and its amplitude from $`b`$ to $`a`$ is $`(-\sin(t/2))^n`$.

On $`[0,\pi]`$ we have $`\cos^n(t/2)\le e^{-nt^2/8}`$ by integrating $`\tan x\ge x`$. Reflecting this bound about $`\pi`$ for the absolute value on the next half period and summing the damped periods gives

```math
2\langle a|R|a\rangle
\le \frac{4\sqrt{2\pi/n}}{1-e^{-2\pi}}.
```

This proves the claimed diagonal estimate.

For either parity write

```math
I_n(u)=\int_0^\infty
e^{-ut}\sin^n(t/2)\,dt .
```

Consecutive intervals of length $`2\pi`$ have ratio $`(-1)^n e^{-2\pi u}`$. On $`[\pi-1/\sqrt n,\pi]`$ the sine power is at least $`(1-1/(8n))^n\ge 7/8`$. Hence

```math
I_n(u)\ge
\frac{7 e^{-\sqrt 2\pi}}{8(1+e^{-2\pi})\sqrt n}.
```

For even $`n`$, $`\langle a|R|b\rangle=I_n(u)/u`$. This already suffices.

### Why the small field matters for odd size

For odd $`n`$, $`R`$ preserves weight parity and the direct amplitude vanishes. One insertion of $`T_0`$ gives

```math
\langle a|RT_0R|b\rangle
=\frac{2(1+1/n)}{1+4u^2}I_n(u).
```

To derive the identity, insert the Fourier representation twice. Each of the $`n`$ summands in $`T_0`$ contributes equally. The spin receiving the Pauli flip gives a cosine, while the remaining $`n-1`$ spins give an even power of a sine. With $`h=t+s`$ and $`v=t-h/2`$ the rotation matrix element is

```math
\begin{aligned}
&\langle a|e^{-itY}T_0 e^{-isY}|b\rangle\\
&\quad=\tfrac12\cos v\,\sin^{n-1}(h/2).
\end{aligned}
```

The change of variables has unit absolute Jacobian. The damping factor is $`e^{-2u\max(|h|/2,|v|)}`$. For $`h\ge 0`$, its integral against $`\cos v`$ over the real line splits at $`|v|=h/2`$ and equals

```math
\frac{4u e^{-uh}}{1+4u^2}
\big[2u\sin(h/2)+\cos(h/2)\big].
```

The resulting integrand in $`h`$ is even. On its positive half, integrate the cosine term by parts using the derivative of $`\sin^n(h/2)`$. Its contribution inside the bracket after integration is $`2u I_n(u)/n`$, which gives the identity. For both parities the coefficient of $`I_n(u)`$ in the lower bound is at least $`2/9`$. This proves the off-diagonal estimate.

## Transfer lemma

We now allow a bus $`B`$ with several levels. Let $`V`$ inject the data at bus level zero and set

```math
\begin{aligned}
H_B&=\begin{pmatrix}D&-gV^\dagger\\-gV&B\end{pmatrix},\\
R_B(E)&=V^\dagger(B-EI)^{-1}V.
\end{aligned}
```

**Sufficient conditions.** Suppose $`B`$ is real symmetric, commutes with the global data flip, satisfies $`B\ge I/2`$ and has norm $`O(n^2)`$. Assume for every $`E\in[-1,0]`$ that

```math
\begin{aligned}
\langle a|R_B(E)|a\rangle &\le 12/\sqrt n,\\
\langle a|R_B(E)|b\rangle &\ge 1/(1000\sqrt n).
\end{aligned}
```

Then $`H_B`$ has the fidelity, gap and width stated above. Taking $`B=A`$ and $`V=I`$ proves the three-body result. The estimates leave room for a [two-body realization](two-body.md) with a larger auxiliary system.

### Excluding low levels elsewhere

Let $`P`$ project onto the data endpoints and $`Q=I-P`$. Remove just the two endpoint vectors **in the lock** and call the compression to the remaining space $`C`$. On the lock part of this complement $`D_Q=D|_Q\ge(n-1)I`$. The Schur complement of the lock in $`C-I/4`$ is bounded below by

```math
\left(\frac14-\frac{g^2}{n-5/4}\right)I\ge 0 .
```

Thus $`C\ge I/4`$ and the third eigenvalue of $`H_B`$ is at least $`1/4`$ by interlacing, including all nonsymmetric sectors.

Let $`U`$ inject the two endpoint vectors via $`V`$ into the bus part of this complement. Define

```math
M(E)=U^\dagger(C-EI)^{-1}U .
```

Eliminating the remaining lock states gives the bus block of the inverse as $`(B-EI-L_E)^{-1}`$ with

```math
L_E=g^2 VQ(D_Q-EI)^{-1}QV^\dagger .
```

Here the inverse on $`Q`$ is extended by zero outside it. For $`E\le 0`$, we have $`0\le L_E\le\theta(B-EI)`$, where $`\theta=2g^2/(n-1)\le\alpha/4`$. Write $`N(E)`$ for the endpoint matrix of $`R_B(E)`$. Inverting and compressing gives

```math
0\le M-N\le\frac{\theta}{1-\theta}N .
```

For a positive semidefinite matrix each off-diagonal entry is bounded in magnitude by the geometric mean of its diagonal entries. Thus on $`[-1,0]`$ the change of each entry is at most $`12\theta/[(1-\theta)\sqrt n]`$, less than $`1/(2000\sqrt n)`$. In particular the common diagonal $`d(E)`$ of $`M`$ is at most $`13/\sqrt n`$ and its off-diagonal $`b(E)`$ is at least $`1/(2000\sqrt n)`$.

### The two low eigenvalues

The eigenvectors of $`M`$ are the normalized GHZ phases $`v_\pm=(|a\rangle\pm|b\rangle)/\sqrt2`$ by flip symmetry. Their eigenvalues $`\lambda_\pm=d\pm b`$ are positive and at most $`26/\sqrt n`$. Moreover

```math
\begin{aligned}
0\le M'(E)&=U^\dagger(C-EI)^{-2}U\\
&\le 4M(E)
\end{aligned}
```

for $`E\le 0`$. A second Schur complement, this time eliminating $`C`$, reduces the eigenvalue equations to

```math
f_\pm(E)=E+g^2\lambda_\pm(E)=0 .
```

Each function is negative at $`-1`$ and positive at zero. On this interval its slope lies between $`1`$ and $`1+104\alpha\varepsilon\lt 2`$. The unique roots satisfy $`E_+\lt E_-\lt 0`$ because $`b(E)\gt 0`$. At $`E_+`$ we have $`f_-(E_+)=-2g^2 b(E_+)`$. The slope bound and $`|E_+|\le 26\alpha\varepsilon`$ give

```math
\frac{\alpha\varepsilon}{2000}
\le E_--E_+\le 26\alpha\varepsilon .
```

For either root, fix the lock endpoint component to $`v_\pm`$. The complement component is $`g(C-E_\pm I)^{-1}Uv_\pm`$. Its squared norm is $`g^2\lambda_\pm'(E_\pm)\le 104\alpha\varepsilon`$. After normalization the corresponding GHZ overlap squared in the lock alone is at least $`1/(1+104\alpha\varepsilon)\ge 1-\varepsilon`$. Tracing out the auxiliary system can only add nonnegative contributions to that overlap.

Finally, the largest eigenvalue is at least $`\lfloor n^2/4\rfloor`$ by testing a middle-weight lock state. The two diagonal blocks have norm $`O(n^2)`$ and the coupling has norm $`g`$. Together these bounds give full spectral width $`\Theta(n^2)`$ and normalized gap $`\Theta(\varepsilon/n^2)`$.

[Scientific account](README.md)
