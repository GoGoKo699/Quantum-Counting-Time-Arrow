# How many count windows suffice?

[Overview](../README.md) · [Observation model](model.md) · [Sharp sources](sources.md) · [Poisson examples](poisson.md)

Let $`D=d^2`$ for a source on a $`d`$-level system in real Hermitian coordinates, or $`D=m`$ for a classical source with $`m`$ states. Set $`k=\lfloor D/3\rfloor`$. We compare full joint count laws on adjacent windows, allowing every choice of positive widths.

**Reversal theorem.** If the record differs from its time reversal, some choice of at most $`2k`$ windows detects the difference. Every record with $`D\le 2`$ is reversible. The [matching construction](sources.md) attains the bound for every $`D\ge 3`$.

**Poisson theorem.** If the record differs from a homogeneous Poisson process of its own mean rate, some choice of at most $`\lfloor(D+1)/3\rfloor`$ windows detects the difference. For $`D=1`$ the record is automatically Poisson. The [Poisson construction](poisson.md) treats sharpness separately.

The key restriction comes from keeping one counting variable fixed across a whole window. If a discrepancy stays hidden for one more window, the representation must gain at least three independent directions at that step. Reversal imposes a further constraint on how those directions can pair.

## One window is an arbitrary power at one field

Write $`r`$ for the stationary column and $`\ell`$ for the normalization row. The [model](model.md) supplies

```math
\begin{gathered}
Lr=0,\qquad \ell L=0,\qquad \ell r=1,\\
M(u)=L+(u-1)J.
\end{gathered}
```

A window of width $`t`$ uses $`e^{tM(u)}`$. In a product the earliest window acts first, on the right. Take $`0\lt u\lt 1`$ throughout. Equality of probability generating functions on this open interval in each variable determines equality of the joint laws.

The matrix exponentials are entire in the widths. Equality for all positive widths is therefore equivalent to equality of every Taylor coefficient at zero. A mixed derivative replaces each window by $`M(u)^n`$, with its own integer $`n\ge 0`$. A nonzero difference in one derivative guarantees a difference for some positive widths. Extracting a derivative is a proof device and requires no access to hidden transitions.

## A growth lemma for one counting variable

Work first with any real affine matrix pencil $`A(u)`$ and a nonzero column $`q`$ satisfying $`A(1)q=0`$. Both applications below have this property. Define

```math
\begin{aligned}
X_{-1}&=0,\\
X_0&=\mathrm{span}\{q\},\\
X_i&=\mathrm{span}_{u,\,n\ge 0}\ A(u)^n X_{i-1},\\
Y_i&=X_i/X_{i-1}.
\end{aligned}
```

Here and below the field ranges over the open interval and only the power is an integer. The zero power makes the spaces nested. Once two consecutive spaces coincide, the common space is invariant under every $`A(u)`$ and all later spaces coincide with it.

**Lemma.** Suppose growth is strict through $`X_{B+1}`$. For each $`1\le i\le B`$ we have $`\dim Y_i\ge 3`$. Moreover the directions generated at a single generic field span at least two dimensions in $`Y_i`$.

To prove this, introduce the induced map and the fixed-field space

```math
\begin{aligned}
T_i(u)&\colon Y_{i-1}\longrightarrow Y_i,\\
{[v]}&\longmapsto [A(u)v],\\
R_i(u)&=\mathrm{span}_{n\ge0}
\{[A(u)^n v]\mid v\in X_{i-1}\}.
\end{aligned}
```

The map is well defined since $`A(u)X_{i-2}\subseteq X_{i-1}`$. For every relevant index,

```math
\mathrm{im}\,T_i(u)\subseteq R_i(u)
\subseteq \ker T_{i+1}(u).
```

The second inclusion follows by taking one more power at the same field. The spaces $`R_i(u)`$ together span $`Y_i`$. Each $`T_i`$ through index $`B+1`$ is a nonzero pencil, since otherwise $`X_{i-1}`$ would already be invariant.

Here *generic* means outside a finite exceptional set. Cayley–Hamilton bounds the powers needed for fixed-field spans by the ambient dimension minus one. Ranks are therefore ranks of finite polynomial matrices and attain their maxima generically. A fixed subspace containing all generic columns also contains the exceptional ones by continuity.

We use a simple fact about a pencil of rank at most one. Either its images lie in a common line or it has the form $`a(u)f`$ for a fixed nonzero covector $`f`$. Indeed, take two independent rank-one members spanning the pencil. If their image vectors and their covectors were both independent, a nontrivial mixture would have rank two. A one-dimensional span poses no difficulty.

Suppose $`R_i(u)`$ were generically a line. It would equal the image of $`T_i(u)`$ generically. A common image line would force $`Y_i`$ to be that line, contradicting the generic nonzero map $`T_{i+1}(u)`$ which kills it. At $`i=1`$ a common image is automatic since $`A(u)q=(u-1)A'(1)q`$. At later indices the other possibility is a common covector. It would kill $`R_{i-1}(u)`$ for generic $`u`$ and hence all of $`Y_{i-1}`$, again impossible.

Thus $`\dim R_i(u)\ge 2`$ generically. The nonzero next map kills this space, so $`\dim Y_i\ge 3`$. In particular

```math
\dim X_B\ge 1+3B,\qquad
\dim X_{B+1}\ge 2+3B.
```

## The Poisson test in the original space

Set $`\lambda=\ell Jr`$ and take

```math
A(u)=M(u)-(u-1)\lambda I,\qquad q=r.
```

The scalar shift divides the generating function by the product of the Poisson generating functions. Matching Poisson through $`B`$ windows says the resulting function is identically one. Thus $`\ell`$ kills every product on $`r`$ with at most $`B`$ blocks of powers and at least one positive power.

If $`B\ge1`$, then

```math
\ell(J-\lambda I)X_B=0.
```

Indeed, on each generating product extend its last block by one power at the same field $`u`$. The output is zero, and $`\ell A(u)=(u-1)\ell(J-\lambda I)`$. This also covers the all-zero powers. For $`B=0`$ the identity follows from the definition of $`\lambda`$.

If growth had stopped by $`X_{B+1}`$, the space $`X_B`$ would be invariant and every later positive-degree product would still have zero output, by applying $`\ell A(u)`$ to its last input. A later failure therefore requires strict growth through $`X_{B+1}`$. The lemma gives $`D\ge 3B+2`$. Taking $`B`$ one below the first failing window count proves the Poisson theorem, including a possible failure in a single window. A comparison with an externally specified *different* rate already fails at the mean.

## Reversal in a doubled space

Use the real space $`E=\mathbb R^D\oplus\mathbb R^D`$ with nondegenerate alternating form

```math
\Omega((a,b),(c,e))=b^{\mathsf T}c-a^{\mathsf T}e.
```

Take

```math
q=\begin{pmatrix}r\\ \ell^{\mathsf T}\end{pmatrix},\qquad
A(u)=\begin{pmatrix}
M(u)&0\\
0&M(u)^{\mathsf T}
\end{pmatrix}.
```

Stationarity and normalization give $`A(1)q=0`$. Each $`A(u)`$ is self-adjoint for $`\Omega`$, meaning $`\Omega(A(u)v,w)=\Omega(v,A(u)w)`$. For a product $`W`$ of powers, $`\Omega(q,Wq)`$ is the forward scalar coefficient minus the one with the block order reversed. Each block carries its own field and power under reversal.

If reversal agrees through $`B`$ windows, moving factors from one side of the pairing to the other gives

```math
\Omega(X_i,X_j)=0\quad\text{whenever }i+j\le B.
```

If a later discrepancy exists, growth is strict through $`X_{B+1}`$. Stabilization any earlier would keep every reachable word in $`X_B`$, where the pairing with $`q`$ vanishes. Thus $`2D\ge 3B+2`$. One window always agrees with its own reversal, so this already settles $`D\le 2`$.

## Why the last two spare dimensions cannot help

Assume $`k\ge 1`$, agreement through $`B=2k`$ windows and a later discrepancy. Put $`X=X_k`$. This space is isotropic, meaning $`\Omega(X,X)=0`$. Write $`X^\perp`$ for its orthogonal space under $`\Omega`$. Nondegeneracy gives $`\dim X^\perp=2D-\dim X`$, so

```math
3k+1\le\dim X\le D\le 3k+2.
```

Consider the alternating form on $`X`$

```math
K(u)(v,w)=\Omega(v,A(u)w).
```

It is alternating by self-adjointness. It kills $`X_{k-1}`$ in either slot because $`A(u)X_{k-1}\subseteq X`$. Hence it descends to an affine pencil on $`Y_k`$. Its kernel there contains $`R_k(u)`$, since advancing any same-field representative one more step stays in $`X`$. The lemma gives

```math
\dim Y_k\le 4,\qquad
\dim R_k(u)\ge 2\quad\text{generically}.
```

Consequently the pencil has rank at most two everywhere.

### The alternating pencil must vanish

A nonzero real alternating form of rank two is a wedge of two independent covectors. This follows by choosing a basis on the two-dimensional quotient by its kernel. A pencil of alternating forms of rank at most two has a common covector factor whenever it is nonzero. To see this, take two independent generators $`F,G`$ if available. Every linear combination has rank at most two, by homogeneity and polynomial continuation from the affine pencil. Then

```math
F\wedge F=G\wedge G=(F+G)\wedge(F+G)=0,
```

so $`F\wedge G=0`$. The four covectors in their decompositions are linearly dependent. Their two supporting planes therefore intersect in a nonzero covector, a factor of both forms. A single generator already has such a factor.

If $`K`$ were nonzero, each generic kernel would lie in the hyperplane annihilated by this common factor. All generic $`R_k(u)`$ would lie there too, contradicting their span. Thus $`K=0`$ and

```math
A(u)X\subseteq X^\perp\quad\text{for every }u.
```

### Closing the invariant space

If $`\dim X=D`$, then $`X=X^\perp`$, contradicting strict growth. Otherwise $`\dim X=D-1=3k+1`$. The quotient $`X^\perp/X`$ is a two-dimensional symplectic space and $`\dim Y_k=3`$. Consider the pencil

```math
Y_k\longrightarrow X^\perp/X,\qquad
[v]\longmapsto [A(u)v].
```

It kills $`R_k(u)`$, so its rank is at most one. If zero, $`X`$ is invariant. A common covector is impossible because the generic $`R_k(u)`$ span $`Y_k`$. The rank-one fact therefore gives a common image line in the quotient.

Let $`W`$ be the preimage of that line in $`X^\perp`$. It is isotropic of dimension $`D`$, hence $`W=W^\perp`$. Also $`A(u)X\subseteq W`$. For any $`w\in W`$ supplementing $`X`$, the alternating form $`\Omega(\cdot,A(u)\cdot)`$ vanishes on all pairs in $`W`$ with one member in $`X`$, and on $`(w,w)`$. It therefore vanishes on $`W\times W`$. This makes $`W`$ invariant under every field.

Since $`q\in W`$, every word would pair to zero with $`q`$. This final contradiction proves the reversal theorem.

The bound counts how many adjacent windows a distinguishing law may require. It supplies neither a universal choice of widths nor a lower bound on the size of a detectable discrepancy. See the [explicit sources](sources.md) for how the required number of windows can grow with the physical dimension.
