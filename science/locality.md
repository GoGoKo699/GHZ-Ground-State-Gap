# From three sites to arbitrary locality

There are two useful ways to group spins. The first gives the right order for every $`3\le k\lt n`$. The second reaches the exact upper bound once two groups can each be flipped by a single term.

## Repetition blocks

Set $`t=\lfloor(k-1)/2\rfloor`$ and partition the data into $`m=\lceil n/t\rceil`$ nonempty blocks, each of size at most $`t`$. Here $`m\ge3`$. Within each block choose one representative. Use the product of all Pauli X operators on the block for its logical X, and the representative's Pauli Z for its logical Z.

Apply the [switch construction](switch.md) to these $`m`$ logical spins, keeping its one auxiliary qubit and a fixed $`\alpha=10^{-4}`$. Use $`m`$ in place of $`n`$ in **every** coefficient. A controlled pair of logical flips touches at most $`2t+1\le k`$ sites. For each block $`B`$ add a unit penalty

```math
Q_B=I-|0^B\rangle\langle0^B|
       -|1^B\rangle\langle1^B|.
```

Here $`0^B`$ and $`1^B`$ denote the two uniform bit strings on that block.

**Full spectrum.** Label a basis state by the representative bits and, in each block, the XOR of every other bit with its representative. The latter labels are invariant under a whole-block flip. At fixed labels, the logical operators act as ordinary Pauli matrices on the representatives. The Hamiltonian is exactly the original switch plus the number of blocks with at least one nonzero relative bit. Each relative pattern labels a separate copy. Thus the lowest two levels are in the uniform copy, because the switch gap is at most $`26\alpha\varepsilon\lt1`$. The width increases by at most $`m`$. The uniform copy maps the two logical endpoints to the two physical endpoints, preserving the GHZ fidelity.

The resulting stoquastic Hamiltonian has gap $`\Theta(\varepsilon)`$ and width $`\Theta(m^2)`$. Since $`k/4\le t\le k/2`$, $`m=\Theta(n/k)`$ with uniform constants. This proves the lower bound for every such $`k`$. At $`k=2`$, the [qudit construction](two-body.md) supplies the remaining case.

## Equality at half the system

Suppose $`\lceil n/2\rceil\le k\lt n`$. Split the data into two blocks of sizes $`\lfloor n/2\rfloor`$ and $`\lceil n/2\rceil`$. No auxiliary site is needed. Let $`P_{=}`$ and $`P_{\ne}`$ compare the two representatives for equality and inequality, respectively. Write $`f=1-\varepsilon`$. This time a block flip acts **only** on its two uniform strings,

```math
U_B=|0^B\rangle\langle1^B|
   +|1^B\rangle\langle0^B|.
```

Take the sum over the two blocks in

```math
\begin{aligned}
H={}&\varepsilon P_{=}+fP_{\ne}\\
&-\tfrac12\sqrt{f\varepsilon}\sum_B U_B
+\tfrac{\varepsilon}{2}\sum_B Q_B .
\end{aligned}
```

The comparison term touches two sites, and every other term fits inside one block. This modification of [complementary spin flips](../references/related-work.md#which-constructions-come-close) controls the largest energy as well as the first gap.

**Both blocks uniform.** Write $`\Phi_\pm`$ for the normalized sum and difference of logical 00 and 11, and $`\Psi_\pm`$ for those of 01 and 10. The minus vectors have energies $`\varepsilon`$ and $`f`$. In the plus basis the matrix is

```math
\begin{pmatrix}
\varepsilon&-\sqrt{f\varepsilon}\\
-\sqrt{f\varepsilon}& f
\end{pmatrix}.
```

Its levels are zero and one. The ground vector $`\sqrt f\,\Phi_++\sqrt\varepsilon\,\Psi_+`$ has squared physical GHZ overlap $`f`$.

**One block nonuniform.** Fix its string. Only the other block can flip. The eigenvalues are

```math
\frac{1+\varepsilon\pm
\sqrt{(f-\varepsilon)^2+f\varepsilon}}{2}.
```

The square root is at most $`f`$ since $`\varepsilon\le f`$. Hence both levels lie in $`[\varepsilon,1]`$.

**Both nonuniform.** No block flips, and the energy is either $`2\varepsilon`$ or $`1`$. A singleton block simply has no nonuniform sector.

The full width is one and the first gap is $`\varepsilon`$. Since $`r=1`$ in the [finite upper bound](bound.md), this is optimal. At $`k=n`$ the projector onto the orthogonal complement of the exact GHZ state instead achieves ratio one.

[Return to the theorem and its interpretation](README.md)
