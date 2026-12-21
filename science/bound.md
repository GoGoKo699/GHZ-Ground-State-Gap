# How far apart are the two configurations?

A single local term cannot connect all zeros to all ones. The same is true of a short product of local terms. This lets us compare a polynomial in the Hamiltonian with the ground projector. The argument adapts the [spectral distance method of Chung and of Bausch and Crosson](../references/related-work.md). We retain both endpoint amplitudes through the conversion to GHZ fidelity.

## A finite bound

Use the [full-space model](README.md#model). For a unique ground state with squared GHZ fidelity $`F\ge 2/3`$, define

```math
r=\left\lfloor\frac{n-1}{k}\right\rfloor,\qquad
\delta=\frac{\Delta}{W}.
```

For $`k\lt n`$ the following inequality holds.

```math
\delta\le \tanh^2\left(
\frac{\mathrm{artanh}\sqrt{1-F}}{r}
\right).
```

In particular, exact fidelity is impossible with a unique ground state. The bound covers arbitrary finite auxiliary systems, interaction graphs and complex matrix elements.

## Turning the marginal into two amplitudes

Write $`|\Omega\rangle`$ for the full ground state. Contract its data register with $`\langle\mathrm{GHZ}_+|`$ and normalize the result to an auxiliary unit vector $`|b\rangle`$. Before normalization its squared norm is $`F`$. Thus the vectors

```math
|u\rangle=|0^n,b\rangle,\qquad
|v\rangle=|1^n,b\rangle
```

have ground-state probabilities $`p=|\langle u|\Omega\rangle|^2`$ and $`q=|\langle v|\Omega\rangle|^2`$ with

```math
F\le \frac{(\sqrt p+\sqrt q)^2}{2}
\le p+q\le 1 .
```

Both probabilities are positive. Every monomial in the expansion of $`H^\ell`$ touches at most $`k\ell`$ data sites. An untouched site supplies a zero inner product, hence

```math
\langle u|H^\ell|v\rangle=0
\qquad (0\le\ell\le r).
```

The auxiliary dimension never enters this argument. Shift and rescale $`H`$ to put its spectrum in $`[0,1]`$ with both endpoints attained. The moment identities persist. If $`\delta=1`$, then $`I-H`$ itself is the ground projector, contradicting the identities since $`pq\gt0`$.

## A polynomial that isolates the ground level

For the Chebyshev polynomial $`T_r`$ of the first kind set

```math
z(x)=\frac{1+\delta-2x}{1-\delta},
\qquad P(x)=\frac{T_r(z(x))}{T_r(z(0))}.
```

Here $`P(0)=1`$. On the excited interval $`[\delta,1]`$, $`z`$ lies in $`[-1,1]`$, so $`|P|\le a`$ with

```math
a=\frac{1}{\cosh(2r\,\mathrm{artanh}\sqrt\delta)} .
```

This follows from $`T_r(\cosh t)=\cosh(rt)`$ and the double-angle identity for $`\cosh`$. The matrix element of $`P(H)`$ between the endpoints is zero. Its ground contribution has magnitude $`\sqrt{pq}`$. The excited contribution must cancel that magnitude, but the two vectors projected off the ground state have lengths $`\sqrt{1-p}`$ and $`\sqrt{1-q}`$. Therefore

```math
\sqrt{pq}\le a\sqrt{(1-p)(1-q)}.
```

## The worst imbalance

Put $`s=p+q`$. The last inequality rules out $`s=1`$ since $`a\lt 1`$. By the fidelity inequality, $`\sqrt{pq}\ge F-s/2`$. Thus

```math
\frac{a^2}{1-a^2}
\ge \frac{pq}{1-s}
\ge \frac{(F-s/2)^2}{1-s}.
```

The derivative of the right side has the sign of $`F-1+s/2`$ because $`F-s/2\gt0`$. It is nonnegative for $`s\ge F\ge 2/3`$. Substitution of $`s=F`$ gives $`a\ge F/(2-F)`$. Using

```math
\frac{2-F}{F}
=\cosh(2\,\mathrm{artanh}\sqrt{1-F})
```

proves the bound. If $`1-F\le\varepsilon\le1/8`$, use $`\mathrm{artanh}\,x\le x/(1-x^2)`$ and $`\tanh x\le x`$ for $`0\le x\lt1`$. Since $`r=\lceil n/k\rceil-1\ge n/(2k)`$, we obtain the uniform estimate

```math
\delta\le \frac{256}{49}\varepsilon(k/n)^2 .
```

For $`r=1`$ the finite bound is stronger and gives $`\delta\le1-F`$ exactly. The [two-block construction](locality.md#equality-at-half-the-system) attains it.

[Next, build a three-body switch](switch.md) · [Scientific account](README.md)
