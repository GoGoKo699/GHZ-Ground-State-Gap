# Two-body interactions with one auxiliary qudit

A switch that turns a pair interaction on and off touches three sites. Here a multilevel switch replaces the controlled pair interaction by transitions between adjacent levels, each coupled to a single data spin. The crucial check is how this changes the energy gap in the full space.

**Claim.** For $`n\ge 3`$ and $`0\lt\varepsilon\le 1/8`$, a stoquastic two-body Hamiltonian on $`n`$ data qubits and one $`O(\log n)`$-level auxiliary site has a unique ground state with reduced GHZ fidelity at least $`1-\varepsilon`$ and

```math
\frac{\Delta}{W}=\Theta(\varepsilon/n^2).
```

The auxiliary qudit counts as one site with unrestricted internal operators. The interaction graph allows all pairs. Encoding the qudit in qubits could increase the locality.

## An exact cancellation

Use the [collective spins and switch Hamiltonian](switch.md), with $`j=n/2`$ and $`J^2=X^2+Y^2+Z^2`$. Recall the two data operators

```math
\begin{aligned}
D&=j^2-Z^2,\\
A&=1+j(j+1)-Z^2-X^2-X/n .
\end{aligned}
```

Scalar shifts stand for multiples of the identity. The term $`-X/n`$ will keep the two endpoints coupled for odd $`n`$.

Fix $`c=256`$. The auxiliary site consists of a lock state $`|\mathrm{lock}\rangle`$ and a **bus**, a chain of $`L`$ levels with

```math
\begin{aligned}
L&=\left\lceil\log_{2c}(c^2 n)\right\rceil,\\
S&=\sum_{\ell=0}^{L-2}|\ell+1\rangle\langle\ell|.
\end{aligned}
```

The auxiliary dimension is $`L+1`$. The shift $`S`$ acts only in the bus. Write $`V\psi=|0\rangle\otimes\psi`$ for injection into its first level. Suppress identity tensor factors on the data and the bus. Use the positive square

```math
B=A+(X-cnS^\dagger)^\dagger(X-cnS^\dagger).
```

The full Hamiltonian in lock and bus blocks is

```math
H_B=\begin{pmatrix}
D&-g V^\dagger\\
-gV&B
\end{pmatrix},
\qquad g^2=\alpha\varepsilon\sqrt n ,
```

with $`g\gt 0`$ and fixed $`0\lt\alpha\le 10^{-4}`$ as in the [transfer lemma](switch.md#transfer-lemma).

The square adds exactly $`X^2`$, canceling the pair term specific to $`A`$. If $`\Pi`$ is the bus projector and $`S`$ is extended by zero on the lock state, then

```math
\begin{aligned}
H_B={}&D+(1+j)\Pi-\Pi X/n\\
&-cn(S+S^\dagger)X+c^2n^2SS^\dagger\\
&-g(|\mathrm{lock}\rangle\langle0|+|0\rangle\langle\mathrm{lock}|).
\end{aligned}
```

The same $`-Z^2`$ acts in **every** auxiliary level. It consists of a scalar and data pairs. Each term linear in $`X`$ couples the auxiliary site to individual spins. All other terms act only on the auxiliary site. All off-diagonal entries are nonpositive in the displayed level basis and data computational basis. The Hamiltonian commutes with the simultaneous bit flip of all data qubits.

Since $`\|X\|=n/2`$ and $`\|S\|=1`$, the sum of term norms in this decomposition, with each data pair and each single-spin coupling counted separately, is $`O(n^2)`$. Here $`S+S^\dagger`$ is one qudit operator. The full width is at least $`\lfloor n^2/4\rfloor`$ by the spread of Rayleigh quotients in the lock block alone. Thus $`W=\Theta(n^2)`$, including all auxiliary levels. The constant in this upper estimate grows as $`c^2`$.

## What the lock sees

For $`-1\le E\le 0`$ put

```math
\begin{aligned}
R_A(E)&=(A-EI)^{-1},\\
R_B(E)&=V^\dagger(B-EI)^{-1}V .
\end{aligned}
```

The positive square gives $`B\ge A\ge I/2`$ on the bus with its data. The useful statement is the following comparison in positive operator order, uniform in $`E,n`$ and $`\varepsilon`$.

```math
\frac{R_A(E)}{1+4/c^2}\ \le\ R_B(E)\ \le\ R_A(E).
```

To see why the added square costs so little, fix the component at level zero and minimize over the others. For $`\Psi=\sum_\ell|\ell\rangle\otimes\psi_\ell`$ define the quadratic form $`M(\psi)=\langle\psi,(A-EI)\psi\rangle`$. The energy $`\langle\Psi,(B-EI)\Psi\rangle`$ is

```math
\begin{aligned}
&\sum_{\ell=0}^{L-1} M(\psi_\ell)\\
&+\sum_{\ell=0}^{L-2}
\|X\psi_\ell-cn\psi_{\ell+1}\|^2\\
&+\|X\psi_{L-1}\|^2 .
\end{aligned}
```

At $`\psi_0=\psi`$ the minimum equals $`\langle\psi,R_B(E)^{-1}\psi\rangle`$ by the Schur complement, or by substituting the minimizer $`(B-EI)^{-1} V R_B(E)^{-1}\psi`$. It is at least $`M(\psi)`$.

For an upper bound use the trial components

```math
\begin{aligned}
T_c&=X/(cn),\qquad q=\|T_c\|=1/(2c),\\
\psi_\ell&=T_c^\ell\psi .
\end{aligned}
```

Every adjacent-level square vanishes. The last square is at most

```math
\begin{aligned}
c^2 n^2 q^{2L}\|\psi\|^2
&\le c^{-2}\|\psi\|^2\\
&\le 2c^{-2}M(\psi),
\end{aligned}
```

where $`q^L\le 1/(c^2 n)`$ explains the logarithmic number of levels.

To estimate the remaining sum, separate the part that commutes with $`T_c`$ by writing $`A-EI=K_E+Y^2`$, where

```math
K_E=1-E+j(j+1)-J^2-X/n.
```

On the entire data space, $`J^2\le j(j+1)I`$, so $`K_E\ge I/2`$. Because $`[K_E,T_c]=0`$, its quadratic form at $`T_c^\ell\psi`$ is at most $`q^{2\ell}`$ times its form at $`\psi`$. For the other part use $`[Y,T_c]=-iZ/(cn)`$. Expanding the commutator with a power gives

```math
\begin{aligned}
\|[Y,T_c^\ell]\|&\le \ell q^\ell,\\
\|YT_c^\ell\psi\|&\le q^\ell
\big(\|Y\psi\|+\ell\|\psi\|\big).
\end{aligned}
```

Squaring and using $`\|\psi\|^2\le 2M(\psi)`$ gives

```math
M(T_c^\ell\psi)\le (2+4\ell^2)q^{2\ell}M(\psi).
```

For $`x=q^2\le 1/16`$, the geometric sum satisfies

```math
\begin{aligned}
&\sum_{\ell\ge1}(2+4\ell^2)x^\ell\\
&\quad=\frac{2x}{1-x}+\frac{4x(1+x)}{(1-x)^3}\\
&\quad\le 8x=2/c^2 .
\end{aligned}
```

Together the extra levels and the terminal square cost at most $`4M(\psi)/c^2`$. Inverting the resulting bounds on the minimum proves the comparison.

## From the comparison to the spectral gap

The two aligned states are $`|a\rangle=|0^n\rangle`$ and $`|b\rangle=|1^n\rangle`$. The [endpoint estimates](switch.md#endpoint-estimates) give

```math
\begin{aligned}
\langle w|R_A|w\rangle&\le 11/\sqrt n
\quad(w=a,b),\\
\langle a|R_A|b\rangle&\ge 1/(500\sqrt n).
\end{aligned}
```

Operator order alone does not compare individual off-diagonal entries. Apply Cauchy–Schwarz to the positive error $`G=R_A-R_B\le (4/c^2)R_A`$ instead. It gives

```math
\begin{aligned}
&|\langle a|G|b\rangle|\\
&\quad\le\sqrt{\langle a|G|a\rangle\langle b|G|b\rangle}\\
&\quad\le 44/(c^2\sqrt n).
\end{aligned}
```

Our choice of $`c`$ thus gives $`\langle a|R_B|b\rangle\ge 1/(1000\sqrt n)`$. Both endpoint diagonals are at most $`11/\sqrt n`$. The real symmetric bus $`B`$ preserves the data flip, has norm $`O(n^2)`$, and satisfies $`B\ge I/2`$. The [transfer lemma](switch.md#transfer-lemma) now gives a unique ground state of reduced GHZ fidelity at least $`1-\varepsilon`$ and a full gap $`\Theta(\varepsilon)`$. Division by the full width proves the claim.

[Back to the scientific account](README.md)
