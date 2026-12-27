# How many windows certify a Poisson record?

A detector may report exactly the independent Poisson law on every short list of adjacent windows. This section establishes the memory cost of passing that test while still producing a time-asymmetric record. The [general reversal problem](sources.md) allows much more freedom in the common law.

## Sharp threshold

Use the stationary single-count [model](model.md) and take an integer $`B\ge 1`$. Assume that every partition into at most $`B`$ adjacent windows, of arbitrary positive lengths, has independent Poisson counts of rate $`\lambda`$. Let $`D=d^2`$ for a quantum memory of Hilbert dimension $`d`$, or $`D=m`$ for a classical chain of $`m`$ states.

* If $`D\lt 3B+2`$, the entire count process is Poisson.
* If $`D\ge 3B+2`$, a source can pass those same tests and reveal time reversal in $`B+1`$ windows. Its unconditional generator can be self-adjoint with a spectral gap at least $`1/2`$ in the time units below.

In particular, a qubit whose count has the exact Poisson law at every duration must produce a Poisson record. A qutrit can hide the time direction even in every pair of adjacent windows. These claims concern complete distributions, with no gaps between the tested windows. A gap is another window with its count ignored.

The [Poisson test in the original space](window-bound.md#the-poisson-test-in-the-original-space) proves necessity. After dividing out the known Poisson factor, any later deviation requires three new linear directions per hidden window, in addition to the stationary column and one final direction. The construction below realizes all of them.

For completeness, when the general bound allows only one window before a Poisson discrepancy, two classical states suffice to exhibit one. Choose a uniform stationary mixture of two constant but distinct click rates. The count variance exceeds the mean by the variance of the conditional mean. This construction also fits a qubit by taking a diagonal jump operator with the two square roots of the rates and an initially diagonal uniform state. There is no hidden-window requirement in this case.

## A source at equality

Use an orthonormal Hermitian basis in Hilbert–Schmidt coordinates with $`e_0=I_d/\sqrt d`$. All other coordinates are traceless. The classical version uses an orthonormal basis with the normalized all-ones vector first. The physical stationary state is uniform. In scalar products its normalization cancels that of the trace row, so we can use $`e_0`$ and $`e_0^{\mathsf{T}}`$ at the two ends. Write $`P=e_{0}e_{0}^{\mathsf{T}}`$.

Choose the following additional distinct basis vectors.

```math
h_0,\ldots,h_B,\qquad p_i,n_i\quad (1\le i\le B).
```

An arrow sends the vector on its left to the indicated vector on its right. Contributions add. All unlisted entries vanish, including entries on extra coordinates.

| Map | Entries |
| --- | --- |
| $`S`$ | $`h_0\to h_0`$, and for each $`i`$, $`h_{i-1}\leftrightarrow n_i`$ and $`p_i\leftrightarrow h_i`$ |
| $`V`$ | $`e_0\to h_0`$, $`h_B\to e_0`$, and for each $`i`$, $`h_{i-1}\to p_i`$ and $`n_i\to -h_i`$ |

Define two jump maps and a generator.

```math
J_\pm=\tfrac12[P+\delta(S\pm V)],\qquad
J=J_+,\qquad L=P+\delta S-I.
```

The recorded outcome is one click for the plus map. The minus map is unobserved. Candidate events have rate one, and the stationary recorded rate is $`1/2`$. For a concrete sufficient choice take

```math
0\lt\delta\le\frac{1}{2s\sqrt{6B+3}},
\qquad s=d\ \text{or}\ s=m
```

in the quantum or classical model, respectively. Each signed perturbation has Frobenius norm $`\sqrt{6B+3}`$ by counting its unit entries. In the quantum case the Choi matrix of $`P`$ is $`I_{d^2}/d`$ in the unnormalized convention. Passing to the Choi matrix preserves the Frobenius norm by reshuffling entries in matrix-unit coordinates. The Hermitian perturbation thus has operator norm at most $`1/(2d)`$, proving complete positivity. Classically each entry of the uniform map is $`1/m`$ and every perturbation entry in the physical basis has magnitude at most $`1/(2m)`$.

The sum of the maps preserves trace and the uniform state. In the quantum realization the Kraus operators of both maps together obey $`\sum_a K_a^\dagger K_a=I_d`$, so their Lindblad generator is precisely $`L`$. Several jump operators can contribute to the same recorded click. On the orthogonal complement of $`e_0`$, the symmetric matrix $`L=-I+\delta S`$ has eigenvalues at most $`-1/2`$. This gives a unique stationary state and fast unconditional relaxation. The recorded map itself lacks the adjoint symmetry. The arrow here is a property of the observed record, with no inference about heat production.

## Why the cancellations survive every duration

For a window with probability generating function (PGF) argument $`0\le u\le1`$, put

```math
a=(1+u)/2,\quad b=(u-1)/2,\quad x=b/a.
```

Then $`M(u)=-I+a[P+\delta(S+xV)]`$. Write $`W(x)=S+xV`$ and $`w_i(x)=xp_i+n_i`$. The two paths into $`h_i`$ have opposite signs, giving

```math
W(x)w_i(x)=h_{i-1}.
```

For $`i\le B`$, $`W(x)h_{i-1}`$ equals $`w_i(x)`$ plus $`p_{i-1}`$ if $`i\ge2`$, or plus $`h_0`$ at the start. In the first window the state stays in the span of $`e_0,h_0,w_1(x)`$. After window $`i\le B`$, it lies in the span of $`e_0`$, the $`h_j`$ with $`j\lt i`$, both intermediate coordinates for each index below $`i`$, and $`w_i(x_i)`$. This follows by induction because that span contains the previous output and is invariant under the current generator. The coordinate $`h_B`$ cannot appear, so no amplitude can return to $`e_0`$ through $`V`$. The scalar evolves at rate $`a-1=(u-1)/2`$ in each window. This is exactly the independent Poisson PGF.

## The first reversal signal

Let $`k=B+1`$ and use subscripts for the $`k`$ windows. At a boundary the previous combination can be written as

```math
w_{i-1}(x_{i-1})=w_{i-1}(x_i)
 +(x_{i-1}-x_i)p_{i-1}.
```

Only the second term can advance in that window. The first belongs to the invariant span for the previous index evaluated at the new field, together with all lower coordinates. Every such contribution stays one window behind and cannot return to the scalar in time. A return by window $`k`$ must advance at every boundary. This allows an exact expression for the difference $`E`$ between the forward PGF and the independent Poisson PGF. Set $`T=\sum_i t_i`$, and define

```math
\begin{aligned}
D_i&=b_i a_{i+1}-a_i b_{i+1},\\
K_i&=\frac{\cosh(\sqrt2\,a_i\delta t_i)-1}
                 {2a_i^2\delta^2},\\
F_c(a,t)&=\sum_{j\ge0}
  \frac{c_j a^j t^{j+2}}{(j+2)!}.
\end{aligned}
```

For the two endpoint sequences use Fibonacci numbers $`f_1=f_2=1`$ with $`f_{j+2}=f_{j+1}+f_j`$.

```math
H_j=\sum_{m=0}^j f_{m+1}\delta^m,\qquad
G_j=\sum_{\substack{0\le m\le j\\m\ \mathrm{even}}}
\delta^m.
```

The resulting expression, with empty products equal to one, is

```math
\begin{aligned}
E={}&e^{-T}\delta^{2k} b_1b_k
   \left(\prod_{i=1}^{k-1}D_i\right)\\
 &{}\times F_H(a_1,t_1)F_G(a_k,t_k)
   \prod_{i=2}^{k-1} K_i .
\end{aligned}
```

Here is a derivation that keeps track of every return. Factor out $`e^{-T}`$ and expand each remaining exponential in powers of $`a_i[P+\delta W(x_i)]`$.

1. In the first window the scalar can wait under $`P`$, then enter $`h_0`$ with weight $`\delta x_1`$. On $`h_0,w_1`$ the remaining matrix before scaling by $`\delta`$ has columns $`(1,1)^{\mathsf{T}},(1,0)^{\mathsf{T}}`$. Reaching $`w_1`$ in $`m+1`$ steps from $`h_0`$ has weight $`f_{m+1}`$ before scaling. Summing over waits gives $`x_1 a_1^2\delta^2 F_H(a_1,t_1)`$.
2. In each interior window the advancing component follows the symmetric three-node path $`p_{i-1},h_{i-1},w_i(x_i)`$. For its adjacency matrix the end-to-end entry of the exponential at argument $`y`$ is $`(\cosh(\sqrt2 y)-1)/2`$, since the even powers of order $`2j\ge2`$ have entry $`2^{j-1}`$ and the odd powers give zero. Multiplying by the change of combination at the boundary gives $`(x_{i-1}-x_i)a_i^2\delta^2 K_i`$.
3. In the last window the advancing component alternates between $`p_B`$ and $`h_B`$ until it reaches $`e_0`$ by the final $`x_k V`$ step. Any extra traversals come in pairs. After returning, only waits under $`P`$ can contribute to the scalar in this same window. This gives $`(x_{k-1}-x_k)x_k a_k^2\delta^2 F_G(a_k,t_k)`$.

Multiplication uses $`a_i a_{i+1}(x_i-x_{i+1})=D_i`$. In particular the reversal exchanges the endpoint functions and introduces the sign $`(-1)^B`$ from the differences.

Choose $`t_1=2`$, all other lengths one, and alternating arguments $`0,1/2,0,1/2,\ldots`$. With independent efficiency $`\eta`$, replace every argument by $`1+\eta(u_i-1)`$. Each $`D_i`$ is then $`\eta(u_i-u_{i+1})/2`$ and $`b_i=\eta(u_i-1)/2`$. For odd $`B`$ the two positive endpoint products add in the reversal difference. For even $`B`$ the endpoint arguments coincide, with common value $`a`$ after the transformation to $`a_i`$. The endpoint difference is positive because

```math
\begin{aligned}
&F_H(a,2) F_G(a,1)\\
&\quad -F_H(a,1)F_G(a,2)\ge \delta a/3.
\end{aligned}
```

To see this, $`H_j/G_j`$ increases at odd steps, and at each positive even step the new ratio of added terms is $`f_{j+1}\ge2`$. The preceding ratio is bounded by $`1/(1-\delta-\delta^2)\lt2`$ since $`\delta\le1/4`$. Pairing terms of indices $`j\gt l`$ in the determinant thus yields nonnegative contributions. The pair $`(1,0)`$ alone gives the displayed bound.

The reversal signal therefore survives every positive efficiency. For fixed $`B`$ and $`\delta`$, its first nonzero power as $`\eta\downarrow0`$ is $`q=B+2`$. The endpoint factor has a nonzero limit and so do all interior factors. This supplies the schedule needed for the [sharp trial cost under loss](loss.md). The constants can be very small even at unit efficiency.

[Return to the project](../README.md)
