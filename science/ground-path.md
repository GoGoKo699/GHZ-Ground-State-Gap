# The gap for a prescribed domain-wall state

How much does it cost to specify where the small amplitude outside the two GHZ configurations goes?
Put it uniformly on the intermediate strings of a single moving wall. Even with arbitrary pair interactions,
the best gap as a fraction of the full spectral width then falls by a factor of order $`n`$ compared with
the [fidelity-only optimum](README.md#theorem).

## The state and the two gap questions

Take even $`n\ge4`$ and $`0\lt\varepsilon\le1/8`$. Write
$`|j\rangle=|1^j0^{n-j}\rangle`$ for $`0\le j\le n`$ and let $`\mathcal M`$ be their span. Set

```math
\beta=a^2=\frac{2\varepsilon}{(n-1)(1-\varepsilon)},
\qquad a\gt0,\qquad Z=2+(n-1)\beta.
```

With $`u=(1,a,\ldots,a,1)`$, the prescribed state is

```math
|d\rangle=\frac{1}{\sqrt Z}\sum_{j=0}^n u_j|j\rangle,
\qquad |\langle G_+|d\rangle|^2=2/Z=1-\varepsilon.
```

**Static optimum.** Range over all Hamiltonians $`H'`$ with terms on at most two sites, arbitrary
connectivity and a unique ground state whose data marginal is exactly $`|d\rangle\langle d|`$.
Allow arbitrary finite auxiliary sites. For the full gap $`\Delta'`$ and width $`W'`$,

```math
\boxed{\displaystyle
\sup_{H'}\frac{\Delta'}{W'}=\Theta(\varepsilon/n^3).}
```

An open qubit chain without auxiliaries attains this order. Its **absolute gap** is
$`\Delta=\Theta(\varepsilon/n^2)`$. We first calculate the chain's entire spectrum, then bound
the fraction for every competitor. All constants are uniform.

## The open chain

Use Pauli matrices $`X_j,Z_j`$, boundary scalars $`Z_0=-I`$, $`Z_{n+1}=I`$, and hopping coefficients
$`\Omega=(-a,-1,\ldots,-1,-a)`$. Let $`N_{bc}`$ count adjacent occurrences of bits $`bc`$ on the
physical chain, and let $`P_{b,j}`$ project site $`j`$ onto bit $`b`$. Take

```math
\begin{aligned}
H_{\mathrm{hop}}&=\frac12\sum_{j=1}^n
 \Omega_j X_j(Z_{j+1}-Z_{j-1}),\\
H&=H_{\mathrm{hop}}+2N_{10}+4N_{01}\\
 &\quad+\beta(P_{0,1}+P_{1,n}).
\end{aligned}
```

Expanding the difference gives only one-site and adjacent-pair terms. The
[wall motion in Local GHZ Stabilization](https://github.com/GoGoKo699/Local-GHZ-Stabilization/blob/46c58b08d43d389a761b47038405a90838376c1c/science/model.md)
flips a spin precisely when its neighbors differ. Here the signs and diagonal energies make the
one-wall Hamiltonian a positive square with the chosen ground amplitudes. For a general method of
prescribing path weights, see [Bausch and Crosson, Lemma 4](https://arxiv.org/abs/1609.08571).

### One wall

Append a fixed bit $`1`$ on the left and $`0`$ on the right for counting walls.
A forward wall $`10`$ at position $`j`$ separates sites $`j`$ and $`j+1`$.
A single wall moves by one position under each allowed flip, so $`\mathcal M`$ is invariant.
Its matrix $`h`$ has diagonal $`(\beta,2,\ldots,2,\beta)`$ and off-diagonal entries $`\Omega_j`$.
In particular $`h=B^\dagger B`$, where

```math
(Bx)_j=
\begin{cases}
a x_0-x_1 & j=1,\\
x_{j-1}-x_j & 2\le j\le n-1,\\
x_{n-1}-a x_n & j=n.
\end{cases}
```

The kernel is the line through $`d`$. Each eigenvector is determined by its first component via
the tridiagonal recurrence, so the levels $`0=\lambda_0\lt\lambda_1\lt\cdots\lt\lambda_n`$
are simple. The positive levels are the eigenvalues of

```math
BB^\dagger=L_{\mathrm{path},n}+
\beta(e_1e_1^\dagger+e_ne_n^\dagger),
```

where $`L_{\mathrm{path},n}`$ is the ordinary graph Laplacian of the path on $`n`$ vertices.
Absolute row sums give $`\lambda_n\le4`$.

### Full spectrum

Each physical string corresponds to an odd set of occupied positions in $`\{0,\ldots,n\}`$.
For $`q`$ reverse walls $`01`$ there are $`2q+1`$ walls in all, alternating forward and reverse.
A flip moves a wall one step into an empty position, preserving their order.
For positions $`x_1\lt\cdots\lt x_{2q+1}`$, multiply the basis vector by

```math
(-1)^{x_2+x_4+\cdots+x_{2q}}.
```

This reverses the sign of every reverse hop and keeps each forward hop unchanged.
All walls now hop with the same matrix elements as in $`h`$. Each reverse wall is interior
and contributes $`4`$ to the diagonal, two more than the corresponding entry of $`h`$.

Thus the sector Hamiltonian is $`2qI`$ plus the sum of $`2q+1`$ copies of $`h`$ acting on
the antisymmetric tensor space. In the ordered exterior basis a collision gives zero and a legal
hop requires no reordering. Taking exterior products of distinct eigenvectors of $`h`$ therefore
gives all energies, counting multiplicity,

```math
\begin{aligned}
E(q,S)&=2q+\sum_{r\in S}\lambda_r,\\
S&\subseteq\{0,\ldots,n\},\qquad |S|=2q+1.
\end{aligned}
```

The lowest energy outside $`\mathcal M`$ is $`2+\lambda_1+\lambda_2`$. The ground state is
unique. Since $`n`$ is even, the largest set includes every level and gives the top energy.
Consequently

```math
\Delta=\lambda_1,\qquad
W=n+\mathrm{Tr}\,h=3n-2+2\beta.
```

### Absolute gap

The constant unit vector in the Rayleigh quotient of $`BB^\dagger`$ gives
$`\Delta\le2\beta/n`$. For the other direction take a real $`x\perp d`$ on the path and
write $`x_j=u_j f_j`$. Then

```math
\|Bx\|^2=\beta\sum_{j=1}^n(f_j-f_{j-1})^2.
```

Under probabilities $`u_j^2/Z`$, the mean of $`f`$ vanishes and its variance is $`\|x\|^2/Z`$.
Comparing with the midpoint of its range bounds this variance by a quarter of the squared range.
Cauchy–Schwarz bounds the squared range by $`n\|Bx\|^2/\beta`$. Since $`h`$ is real symmetric,
real trial vectors suffice. This proves

```math
\boxed{\displaystyle \frac{4\beta}{Zn}\le\Delta\le\frac{2\beta}{n}.}
```

The full width grows linearly even though the one-wall width stays bounded. Charging every sector
gives the claimed lower bound on the optimal gap fraction.

## Upper bound for arbitrary pairs

Purity of the prescribed data marginal forces the full ground vector to factor as
$`|d\rangle\otimes|\chi\rangle`$. Taking the matrix element in $`|\chi\rangle`$ leaves
at most two-site terms on the data. By the variational principle the width can only decrease
and the gap can only increase, since every trial vector orthogonal to $`d`$ lifts to one
orthogonal to the full ground vector. We can therefore work with data qubits alone.

### A test vector with flat ends

Suppose $`n\ge20`$. Choose $`f_j=1`$ through $`j=5`$ and $`f_j=-1`$ from $`j=n-5`$ onward,
with linear interpolation between. The vector $`x_j=u_j f_j`$ on the path is orthogonal to $`d`$
by reflection and has squared norm at least two. Write $`H'_{jk}=\langle j|H'|k\rangle`$.
Expanding the square and using the ground equation at energy $`E'_0`$ gives

```math
\begin{aligned}
&\langle x|(H'-E'_0 I)|x\rangle\\
&\quad=-\sum_{j\lt k}\mathrm{Re}(H'_{jk})\,u_j u_k(f_j-f_k)^2.
\end{aligned}
```

This identity allows complex entries and couplings out of $`\mathcal M`$.
Only $`k-j\le2`$ occurs by locality. Call an edge active if $`f_j\ne f_k`$.
The flat ends ensure $`u_j u_k=\beta`$ on every active edge, and the slope gives
$`|f_j-f_k|\le8/n`$. It remains to control the sum of active entry magnitudes by the full width.

### The ground equation outside the path

Let $`C_{ri}`$ be the sum of the absolute values of the nine coefficients of
$`A_r B_i`$ with $`A,B\in\{X,Y,Z\}`$ in the Pauli expansion of $`H'`$, for $`r\lt i`$.
A double flip on $`r,i`$ has magnitude at most $`C_{ri}`$. A single flip can depend on
every spectator spin. The zero amplitude of an off-path string will constrain this dependence.

For an active single flip at $`6\le i\le n-5`$ set $`j=i-4`$ and define
$`g_i(k)=\langle k|X_i H'|k\rangle`$ for $`k\lt i`$. The desired entry is $`g_i(i-1)`$.
The distance from $`X_i|j\rangle`$ to $`|k\rangle`$ is $`1+|k-j|`$ for $`k\lt i`$
and $`k-j-1\ge3`$ otherwise. Hence the ground equation in that off-path row involves
only $`j-1,j,j+1`$, all with amplitude $`a`$. The two outer entries are double flips, so

```math
|g_i(j)|\le C_{i-4,i}+C_{i-3,i}.
```

Changing the input from $`|j\rangle`$ to $`|i-1\rangle`$ changes only three spectator bits.
A term flipping $`i`$ can detect one of these changes only if it acts on that spectator too.
Thus

```math
|g_i(i-1)-g_i(j)|\le2\sum_{r=i-3}^{i-1}C_{ri}.
```

Each double flip on the path uses adjacent sites. Including these entries gives

```math
\sum_{\mathrm{active}\ j\lt k}|H'_{jk}|
\le3\sum_{1\le i-r\le4} C_{ri}.
```

### Charging the pair coefficients to the width

For each separation from one through four, split the edges into two matchings by alternating
along each arithmetic progression of sites. Fix one matching and one Pauli pair $`A,B`$.
For coefficient $`c`$ on a matched edge, form the two density matrices

```math
\rho_\pm(c)=\frac{I\pm\mathrm{sgn}(c)A\otimes B}{4}.
```

Take their products, choosing the same sign on all edges and leaving unmatched spins maximally mixed.
Every one-site marginal is maximally mixed, so terms connecting different edges have zero mean.
On each edge Pauli orthogonality isolates the chosen coefficient. The two mean energies differ
by $`2\sum |c|\le W'`$. Summing over $`4\cdot2\cdot9`$ classes gives

```math
\sum_{1\le i-r\le4}C_{ri}\le36W'.
```

The trial quotient therefore yields

```math
\frac{\Delta'}{W'}\le
\frac{\beta}{2}\left(\frac{8}{n}\right)^2 3\cdot36
=\frac{3456\beta}{n^2}.
```

For $`4\le n\lt20`$, the two ideal GHZ phases have the same mean energy under any two-site
Hamiltonian. The minus phase is orthogonal to $`d`$ and the plus phase has excited weight
$`\varepsilon`$, so $`\Delta'\le\varepsilon W'`$. This covers the finite remaining sizes with
a uniform constant. The sharper asymptotic bound uses the prescribed support and amplitudes.
The [broader optimization](README.md#theorem) allows the ground state to vary at fixed GHZ fidelity.

## Six qubits and the first excitation

For $`n=6`$ and $`a=1/5`$, $`Z=11/5`$ and $`\varepsilon=1/11`$. The lowest eigenvector of
$`BB^\dagger`$ can be taken strictly positive by irreducibility and negative off-diagonals.
Simplicity makes it reflection-even. In the orthonormal basis of symmetric site pairs,
the even block is

```math
\begin{pmatrix}
1+\beta&-1&0\\
-1&2&-1\\
0&-1&1
\end{pmatrix}.
```

The full Hamiltonian gap is the smallest root of

```math
25x^3-101x^2+78x-1=0.
```

This gives $`\Delta\approx0.013039983656364`$, $`W=16.08`$ and a lowest off-path energy of
about $`2.305664007454`$. The [finite checks](../verification/README.md) test the full spin matrix.

## From the gap to the endpoint defects

For any chain size above, let $`v`$ be the normalized first excitation. Its two endpoint equations are

```math
a(a v_0-v_1)=\Delta v_0,\qquad
a(a v_n-v_{n-1})=\Delta v_n.
```

The two differences in parentheses are the only defects that adjacent-pair jumps annihilating
$`d`$ can detect on the path. The endpoint resets send these amplitudes to $`|0\rangle`$ and
$`|n\rangle`$, respectively. Their total jump rate also measures the sensitivity of the gap
to the boundary penalty. Indeed $`w=Bv/\sqrt\Delta`$ is a unit lowest eigenvector of
$`BB^\dagger`$. Differentiating its simple eigenvalue at fixed $`n`$ gives
$`\partial_\beta\Delta=|w_1|^2+|w_n|^2`$. Thus

```math
\kappa_*=\frac{\Delta^2}{\beta}(|v_0|^2+|v_n|^2)
=\Delta\,\partial_\beta\Delta.
```

For the six-qubit example this gives $`\kappa_*\approx0.004156373549354`$.
To see why the endpoint weight stays large, write $`v_j=u_j f_j`$ as in the gap proof.
The squared range of real $`f`$ is at most $`n\Delta/\beta\le2`$. Its mean vanishes, so
the total interior mass is at most $`2(n-1)\beta\le4/7`$. Hence
$`\kappa_*/\Delta=\Theta(1/n)`$.

A small initial jump rate alone does not determine a mixing time.
[Local GHZ Stabilization proves the dynamical bounds](https://github.com/GoGoKo699/Local-GHZ-Stabilization/blob/a15c953d2ca13cda14655495a5383981adda5edf/science/boundary-mixing.md)
for this fixed Hamiltonian, with time-independent adjacent-pair jumps annihilating $`d`$,
squared operator norms summing to at most six per bond and no auxiliaries.
Optimal worst-input mixing to trace distance $`1/4`$ takes $`\Theta(n^3/\varepsilon)`$,
a factor of order $`n`$ longer than the inverse absolute gap.

[Scientific account](README.md) · [Related work](../references/related-work.md)
