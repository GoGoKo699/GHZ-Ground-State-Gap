# How alternating signs accelerate preparation

The [positive path Hamiltonian](ground-path.md) isolates the prescribed vector as a ground state. For preparation we can keep that vector at zero energy and put other levels on **both sides** of zero. Alternating the signs of neighboring terms then makes a slowly varying amplitude error detectable within a time proportional to $`n/\sqrt{\varepsilon}`$.

We prove the decay estimate needed by the [four-site reservoir](https://github.com/GoGoKo699/GHZ-Stabilization-Speed-Limit/blob/f1cfd6f5e287b019da57ef9d68f638bec7415a52/science/positive-wall.md) and a direct lower bound for arbitrary bounded-range generators with this exact stationary state. The reservoir supplies the local implementation, recycling and convergence from arbitrary inputs. The [interval-jump bound](https://github.com/GoGoKo699/Local-GHZ-Stabilization/blob/a1c3bd19a85dcf0df26ba5bebede6d256f358795/science/interval-jumps.md) explains why simply widening the dark jumps while keeping the positive Hamiltonian cannot achieve the same order.

## The path before the first jump

Take even $`n\ge2`$ and $`0\lt\varepsilon\le1/8`$. Label the strings $`|1^j0^{n-j}\rangle`$ by $`j=0,\ldots,n`$. Define the target in their span by

```math
\begin{aligned}
u&=(1,a,\ldots,a,1)^T,\qquad a\gt0,\\
a^2&=\frac{2\varepsilon}{(n-1)(1-\varepsilon)},\\
Z&=\|u\|^2=\frac{2}{1-\varepsilon},\qquad d=u/\sqrt Z.
\end{aligned}
```

Its squared overlap with the positive GHZ state is $`1-\varepsilon`$. In the path space write $`Q=I-dd^\dagger`$. Given amplitudes $`x`$, weight the two endpoints by $`a`$ to obtain $`z=(ax_0,x_1,\ldots,x_{n-1},ax_n)^T`$. Set

```math
\begin{aligned}
(Bx)_j&=z_{j-1}-z_j,\qquad 1\le j\le n,\\
S&=\mathrm{diag}(1,-1,\ldots,1,-1),\\
H_p&=B^\dagger S B,\qquad K=B^\dagger B,\\
A&=-iH_p-\gamma K/2,\qquad \gamma=\sqrt{\varepsilon}/n .
\end{aligned}
```

The rows of $`B`$ are independent and $`Bd=0`$. Both $`A`$ and $`A^\dagger`$ kill $`d`$. When the Hamiltonian and total jump effect restrict to $`H_p`$ and $`\gamma K`$, respectively, the largest probability of no jump from a unit vector orthogonal to $`d`$ on the path is $`\|e^{sA}Q\|^2`$. Here $`s`$ is working time. The four-site implementation uses physical time $`36s`$ under the unit per-site budget.

**Path estimate.** Uniformly for $`s\ge0`$,

```math
\begin{aligned}
\|e^{sA}Q\|^2&\le\tfrac53 e^{-0.28\gamma s},\\
\|e^{8A/\gamma}Q\|^2&\lt0.18 .
\end{aligned}
```

A small value means most of this population has jumped. The post-jump states still have to reach the target.

## Exchanging two neighboring differences

Let $`R`$ swap rows $`(1,2),(3,4),\ldots`$. On path amplitudes let $`J`$ fix even coordinates and send each odd coordinate to $`z_{j-1}+z_{j+1}-x_j`$. This reflects the middle amplitude of each triple about the average of its weighted neighbors. The two consecutive differences exchange places. Subtracting them gives the change in the middle amplitude, so

```math
BJ=RB,\qquad \|(J-I)x\|\le\sqrt2\|Bx\|.
```

To invert a difference on the orthogonal space, put $`U=(B^+)^\dagger`$ with the Moore–Penrose inverse. Then $`B^\dagger U=Q`$ and $`UB^\dagger=I`$. We need only one power of its norm.

For real $`x\perp d`$ let $`f_j=x_j/u_j`$. Under weights $`u_j^2/Z`$ the mean is zero and variance is $`\|x\|^2/Z`$. Comparison with the midpoint of the range bounds the variance by one quarter the squared range. Telescoping between extrema and using Cauchy–Schwarz bounds the squared range by $`n\|Bx\|^2/a^2`$. Since $`K`$ is real symmetric this proves

```math
\begin{aligned}
\lambda_{\min}(BB^\dagger)&\ge\frac{4a^2}{Zn}
=\frac{4\varepsilon}{n(n-1)},\\
\gamma\|U\|&\le1/2 .
\end{aligned}
```

A second factor of $`\|U\|`$ would cost too much. Instead use the projections $`P_\pm=(I\pm R)/2`$. The odd entries of $`B^\dagger Ux`$ are the within-pair differences up to sign. Thus

```math
\|P_-Ux\|^2=\frac12\sum_{j\ \mathrm{odd}}|(Qx)_j|^2 .
```

Because $`SR=-RS`$, the product $`RS`$ is skew-Hermitian and interchanges the two eigenspaces of $`R`$. The matrix $`L=i\gamma U^\dagger RSU`$ is Hermitian. Its two cross terms each contain one bounded factor $`P_-U`$. Also $`BU^\dagger=I`$, so

```math
\begin{aligned}
\|L\|&\le2\gamma\|U\|\|P_-U\|\le1/\sqrt2,\\
\|BL\|&\le\gamma\|U\|\le1/2 .
\end{aligned}
```

The key identity follows by cancelling the two signs in $`LH_p`$ and taking the adjoint.

```math
\begin{aligned}
LH_p&=i\gamma U^\dagger RB=i\gamma QJ,\\
i[H_p,L]&=\gamma(J^\dagger Q+QJ).
\end{aligned}
```

## Controlling transient behavior

Along $`x'=Ax`$ with $`x\perp d`$, put $`E=x^\dagger(I-L/3)x`$. Then $`3\|x\|^2/4\le E\le5\|x\|^2/4`$. Evaluate the derivative at a unit vector with $`b=\|Bx\|`$. The commutator above supplies damping even when $`b`$ is small, because $`Jx`$ is then close to $`x`$.

```math
\begin{aligned}
-E'/\gamma
&=b^2+\tfrac23\mathrm{Re}\langle x,Jx\rangle\\
&\quad-\tfrac13\mathrm{Re}\langle Bx,BLx\rangle\\
&\ge b^2+\tfrac23-\left(\tfrac{2\sqrt2}{3}+\tfrac16\right)b\\
&\ge(63-8\sqrt2)/144\gt0.35 .
\end{aligned}
```

By homogeneity $`E'\le-0.35\gamma\|x\|^2\le-0.28\gamma E`$. Integration proves the path estimate, including its prefactor for finite times.

## A control with positive signs

Replace $`S`$ by $`I`$ and leave the damping unchanged. The two parts of $`A`$ now commute, so the slowest excited state of $`K`$ gives squared survival $`\exp[-8\lambda_{\min}(BB^\dagger)]`$ at $`8/\gamma`$. Testing $`BB^\dagger`$ on a constant unit vector bounds its least eigenvalue by $`2a^2/n`$. This survival tends to one with increasing chain length.

For $`n=6`$ and $`\varepsilon=1/11`$, the [numerical check](../verification/README.md#signed-path) gives **0.000233268789** with alternating signs and **0.900937069261** with positive signs. Without the projection the squared norm is one in both cases. The [fixed-chain pair-jump theorem](https://github.com/GoGoKo699/Local-GHZ-Stabilization/blob/f986230ee1bf046e4085e5c0ddca48406f694749/science/boundary-mixing.md) optimizes a different class of jumps.

## A direct lower bound for arbitrary local terms

The [general GHZ speed limit](https://github.com/GoGoKo699/GHZ-Stabilization-Speed-Limit/blob/9bc4349a39ea47d2e0a75b4f4f3a992f807e0fe8/science/speed-limit.md) applies to this target. Here is an independent argument that exploits its sparse support. Now use $`R`$ for a fixed interval length and work on the entire chain. Take $`n\ge8R`$. Allow any time-independent Lindblad generator on these qubits with stationary state $`dd^\dagger`$. For Hamiltonian terms $`h_X`$ and jumps $`C_\alpha`$ on intervals of at most $`R`$ sites, require at each site $`i`$

```math
\sum_{X\ni i}\|h_X\|+
\sum_{\alpha:\,i\in X_\alpha}\|C_\alpha\|^2\le1 .
```

Then the time to trace distance $`1/4`$ from every input is $`\Omega_R(n/\sqrt{\varepsilon})`$. The terms can couple the path to other strings.

### Removing scalar jump amplitudes

Taking a diagonal matrix element of the stationary equation in any $`w\perp d`$ gives $`\sum_\alpha|\langle w,C_\alpha d\rangle|^2=0`$. Each jump satisfies $`Cd=cd`$. Replace it by $`D=C-cI`$ and add $`i(\bar c C-cC^\dagger)/2`$ to the Hamiltonian. Expanding the dissipator shows that the generator is unchanged. The correction has norm at most $`\|C\|^2`$ and $`\|D\|\le2\|C\|`$. The new jumps annihilate $`d`$, so the new Hamiltonian has $`d`$ as an eigenvector. Subtract its eigenvalue as a global scalar and write

```math
G=-iH_{\rm new}-\tfrac12\sum_\alpha D_\alpha^\dagger D_\alpha .
```

Thus $`Gd=0`$ and $`e^{tG}`$ is contractive since $`G+G^\dagger\le0`$. Each off-diagonal entry of $`G`$ has modulus at most three. Choose a site where the two strings differ. Only terms touching that site contribute, and the original budget bounds their summed norms including the corrections.

### A slowly changing relative phase

Set $`v_j=d_j f_j`$ on the path and zero elsewhere. Choose $`f_j=1`$ for $`j\le2R`$, $`f_j=-1`$ for $`j\ge n-2R`$, and interpolate linearly in between. The absolute slope is at most $`4/n`$. Reflection gives $`v\perp d`$, and the endpoints alone give $`\|v\|^2\ge1-\varepsilon`$.

For a computational string $`y`$, denote $`\langle y|G|j\rangle`$ by $`G_{yj}`$. On a path row choose the corresponding wall label $`k`$. On any other nonzero row of the path columns choose one contributing label $`k`$. Subtracting $`f_k(Gd)_y`$ gives

```math
(Gv)_y=\sum_j G_{yj}d_j(f_j-f_k).
```

Each contributing label differs from $`y`$ in at most $`R`$ bits, and two wall strings differ in exactly the distance between their labels. Hence $`|j-k|\le2R`$. The plateaus eliminate both endpoint columns. The diagonal cancels as well. Each remaining summand is bounded by $`3\sqrt{\varepsilon/(n-1)}\,8R/n`$.

To count rows, fix a surviving column $`j`$. The two distinct walls $`j,k`$ differ on a contiguous block of at most $`2R`$ sites touching site $`j`$ or $`j+1`$. At such a site one of the transitions to $`y`$ must flip a bit. Any flip outside that block is shared by both transitions, so it lies within the same length-$`R`$ interval as this particular flip. If one transition is diagonal there are no shared flips. Thus all changes from wall $`j`$ to $`y`$ lie in $`[j-2R+1,j+2R]`$, clipped to the chain. At most $`2^{4R}`$ rows survive per column, and at most $`2R+1`$ labels contribute per row.

Squaring the row sums by Cauchy–Schwarz and counting the $`n-1`$ possible interior columns yields

```math
\|Gv\|\le24R\,2^{2R}\sqrt{2R+1}\,
\frac{\sqrt{\varepsilon}}{n}.
```

### From a vector estimate to a time

Put $`w=v/\|v\|`$. Integrating $`e^{sG}Gw`$ gives $`\|e^{tG}w-w\|\le t\|Gw\|`$. From initial state $`ww^\dagger`$, the total state dominates $`e^{tG}ww^\dagger e^{tG^\dagger}`$ in positive order. Indeed, variation of constants adds the positive jump gains conjugated by the same propagator. The outcome $`ww^\dagger`$ has zero probability in the target and at least $`|\langle w,e^{tG}w\rangle|^2`$ in the evolved state. Trace distance at most $`1/4`$ therefore requires $`t\|Gw\|\ge1/2`$. This proves the asserted order uniformly in the designed infidelity.

[Scientific overview](README.md) · [Prescribed ground state](ground-path.md) · [Finite checks](../verification/README.md)
