# A source that uses every window

[Observation model](model.md) · [Upper bound](window-bound.md) · [Poisson comparison](poisson.md) · [Loss](loss.md)

A path can carry a sign even though click probabilities cannot be negative. The path below describes the evolution of **coordinates** of a state. We first build positive physical operations. In those coordinates two routes cancel unless the detector changes its counting variable between the two steps. Put the only directional transition at the far end, so its effect has to cross those routes twice.

## A pair of physical operations

Fix $`k\ge1`$ and $`D\ge 3k`$. Use a real Hilbert–Schmidt orthonormal basis of Hermitian matrices in dimension $`d`$ with $`D=d^2`$. Take the first vector $`e_0=I_d/\sqrt d`$. Equivalently, for the classical construction use $`D=m`$ and the normalized all-ones vector followed by any orthonormal complement. Put $`P=e_{0}e_{0}^{\mathsf T}`$. This map resets a normalized state to the uniform state.

Choose the following distinct coordinates, with any others unused.

| Coordinates | Number | Role |
| --- | ---: | --- |
| $`e_0`$ | 1 | carries total weight |
| $`h_0,\ldots,h_{k-1}`$ | $`k`$ | successive junctions |
| $`p_i,n_i`$ for $`1\le i\le k-1`$ | $`2(k-1)`$ | alternative routes |
| $`c`$ | 1 | endpoint where order matters |

An edge from one basis vector to another specifies a matrix entry in the destination row and source column. Add these entries, leaving all others zero. Each two-way edge has weight one in both directions unless specified.

* Connect $`e_0`$ and $`h_0`$ both ways in $`V`$.
* Between $`h_{i-1}`$ and $`h_i`$ place a diamond. Via $`p_i`$ the first edge is in $`V`$ and the second in $`S`$. Via $`n_i`$ the first edge is in $`S`$ and the second in $`V`$ with weight **minus one**. All four edges are two-way with the same respective weights in reverse.
* Connect $`h_{k-1}`$ and $`c`$ both ways in $`S`$. Add a single directed edge from $`c`$ to $`h_{k-1}`$ in $`V`$.

At rate-one Poisson attempts, use the instrument

```math
J_\pm=\tfrac12[P+\delta(S\pm V)] .
```

Only the plus outcome is a click. An observer sees no attempt times for silent outcomes. Let $`s=d`$ in the quantum realization and $`s=m`$ classically. A sufficient choice is

```math
0\lt\delta\le\frac{1}{2s\sqrt{8k-1}}.
```

Indeed the squared Frobenius norms of $`S\pm V`$ are at most $`2+8(k-1)+5`$, including the overlapping endpoint entries. In quantum coordinates, converting to matrix units preserves this norm, as does reshuffling into an unnormalized Choi matrix. The perturbation to the Choi matrix of the reset has operator norm at most $`1/(2d)`$. The reset has Choi matrix $`I_{d^2}/d`$, so both operations are completely positive. In classical coordinates the perturbation changes each reset entry $`1/m`$ by at most $`1/(2m)`$.

The sum preserves normalization and the uniform state since $`S`$ has zero first row and column. Taking the combined Kraus operators as Lindblad jump operators gives exactly

```math
L=P+\delta S-I,\qquad J=J_+.
```

There is no uncharged persistent controller. The rate-one description is the jump expansion of the autonomous generator. The stationary intensity is $`1/2`$. The unconditional generator is self-adjoint in these coordinates. Its restriction off the scalar mode has eigenvalues at most $`-1/2`$, so the uniform state is unique and relaxation is fast. The counted map itself lacks that symmetry. This distinction allows an arrow in the record even when the generator satisfies detailed balance at the uniform state.

## Why fewer windows cannot work

Let $`a=(1+u)/2`$ and $`x=(u-1)/(u+1)`$. Each propagator is

```math
e^{t M(u)}=e^{-t}\exp\{ta[P+\delta(S+xV)]\}.
```

Expand the second exponential into powers. At its two ends the factors from normalizing the stationary column and the trace cancel. A contribution is a walk from $`e_0`$ back to itself. Each step has the field of its window. The scalar waits under $`P`$. Any other step carries $`\delta`$. The factors from the window widths, $`a`$ and factorials are common at fixed step counts per window.

Reversal replaces each matrix by its transpose in the original product. The only changed entries are at $`c`$. A visit must leave the last junction and immediately return. With fields $`x,y`$ on those two steps, the weights after removing $`\delta^2`$ are $`1+y`$ and $`1+x`$, respectively. Without a boundary inside some such visit the difference is zero.

A passage between neighboring junctions always uses two steps. Sum its two intermediate choices while keeping the junctions and the step times fixed. The forward passage has weight $`x-y`$ and the return has $`y-x`$ after removing $`\delta^2`$. A passage entirely inside one window vanishes. An excursion back to the same junction imposes no such requirement. Grouping by this sequence of junctions is legitimate because intermediate nodes have no other neighbors and the series converge absolutely.

To see a changed visit one must cross each diamond going out and coming back. The $`2(k-1)`$ crossings and the changed visit use disjoint pairs of steps. Each requires its own interior boundary. Thus every list of fewer than $`2k`$ windows agrees exactly, for every set of widths.

## An explicit distinguishing experiment

Use $`2k`$ equal windows of length $`t`$ and alternate $`u_i=0,1/2,0,1/2,\ldots`$. The recorded statistic is zero if any odd window is occupied. Otherwise it is two to the negative of the total count in the even windows. All trials enter its mean.

The shortest walk contributing to the difference has $`4k`$ steps. It enters the first junction, crosses every diamond, visits the endpoint, retraces the junctions and exits. Each window must contain precisely two steps. The first and last steps have respective weights $`x_1,x_{2k}`$ after removing $`\delta`$. Each of the $`k-1`$ return crossings and the endpoint difference reverses a sign. Consequently the first term of $`G-G^{\mathrm R}`$ is

```math
\begin{aligned}
&(-1)^k\frac{(\delta t)^{4k}}{2^{2k}}
 \left(\prod_{i=1}^{2k} a_i^2\right)\\
&\quad{}\times x_{1} x_{2k}
 \prod_{i=1}^{2k-1}(x_i-x_{i+1}) .
\end{aligned}
```

All omitted terms are of order $`t^{4k+1}`$ or higher. The coefficient is nonzero. This proves sharpness for sufficiently short positive durations. For $`k=1`$ there is no diamond and the three modes give the two-window factor $`x_1x_2(x_2-x_1)`$. Taking $`k=\lfloor D/3\rfloor`$ proves the [claimed worst case](window-bound.md) with zero, one or two unused modes.

## What survives thinning

For efficiency $`\eta`$ replace $`u_i`$ by $`1+\eta(u_i-1)`$. Put $`b_i=\eta(u_i-1)/2`$, so $`a_i=1+b_i`$ and $`x_i=b_i/a_i`$. The field product in the preceding display, including the factors $`a_i^2`$, simplifies exactly to

```math
b_{1} b_{2k}\prod_{i=1}^{2k-1}(b_i-b_{i+1}).
```

Its degree is $`q=2k+1`$. By joint analyticity the coefficient of $`\eta^q`$ is therefore nonzero for every sufficiently small fixed positive $`t`$. The [moment argument](loss.md) excludes every smaller degree for all partitions, including finer ones. Choose such a duration before taking the low-efficiency limit. This is the matching count schedule in the trial-cost theorem.

A cubic signal is possible with a qubit. For a qutrit, $`D=9`$ permits $`k=3`$ and a seventh-order signal after five-window agreement. High-order visibility can be extremely weak. The [finite checks](../verification/README.md) report actual contrasts at a separate unit-width setting.
