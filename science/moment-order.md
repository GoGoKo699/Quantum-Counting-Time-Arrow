# Two windows can hide the weakest signal

[Model](model.md) · [Window bound](window-bound.md) · [Trial cost](loss.md)

The number of windows measures the temporal detail a detector has to retain. A different resource is the number of clicks that must survive before a directional signal appears in correlations.

**Theorem.** For any fixed irreversible source in the model, let $`q`$ be the first order where the forward and reflected factorial moment measures differ. On every positive finite horizon,

```math
3\le q\le 2D-3.
```

For every allowed $`D\ge3`$ the upper endpoint occurs in a source that needs only two count windows. The unconditional dynamics can again be self-adjoint and rapidly relaxing.

Here $`D=d^2`$ for a quantum source and $`D=m`$ classically. The [loss argument](loss.md) applies starting at the first differing density. The optimal number of independent trials with all surviving timestamps is of order

```math
\frac{(\eta+\gamma)^q}{\eta^{2q}}
```

as efficiency $`\eta`$ falls to zero, uniformly over bounded dark rates $`\gamma`$ in fixed time units. Some finite partition attains this order. Constants depend on the source and fixed horizon. Even a small value of $`q`$ can coexist with a tiny prefactor in the signal.

## Counting insertions instead of windows

At $`j`$ ordered distinct event times, let $`s_i`$ be the gap from time $`i`$ to time $`i+1`$. The factorial density is

```math
f_j=\ell J e^{s_{j-1}L} J\cdots e^{s_1 L}Jr.
```

Each insertion specifies an event. All intervening events are allowed, so the propagators are unconditional. Stationarity removes the two exterior intervals. The reverse density has the gaps in reverse order, giving agreement at orders one and two. Analyticity on the open simplex makes a nonzero difference detectable on every positive horizon. The [density bound and inclusion-exclusion formula](loss.md) show that equality at every order implies the same record law.

Return to the [doubled space and alternating form](window-bound.md#reversal-in-a-doubled-space). Write $`v=(r,\ell^{\mathsf T})`$ in column-pair notation, and set

```math
A=L\oplus L^{\mathsf T},\qquad
C=J\oplus J^{\mathsf T}.
```

These maps are self-adjoint for $`\Omega`$, and $`Av=0`$. Let $`U_i`$ span words on $`v`$ with at most $`i`$ insertions of $`C`$ and any number of $`A`$ factors. Equivalently,

```math
\begin{aligned}
U_0&=\mathrm{span}\{v\},\\
U_i&=U_{i-1}+\sum_{a\ge0} A^a C U_{i-1}.
\end{aligned}
```

All these spaces are invariant under $`A`$. If a step fails to enlarge the space, it is also invariant under $`C`$. By Taylor expansion in the gaps, agreement through order $`b`$ gives $`\Omega(U_i,U_j)=0`$ for $`i+j\le b`$. Move a word across the pairing in reverse order. Exterior powers of $`A`$ vanish against the stationary endpoints.

Suppose there is agreement through $`2D-3`$ but a later discrepancy. Growth must remain strict until that discrepancy. Then $`U_{D-2}`$ is orthogonal to $`U_{D-1}`$. Their dimensions sum to at most $`2D`$, and the former dimension is at least $`D-1`$ and strictly smaller than the latter. Thus $`U_{D-2}`$ has dimension $`D-1`$, with every preceding increment exactly one.

Consequently $`U_i`$ is spanned by $`v,Cv,\ldots,C^iv`$ through $`i=D-2`$. At each step the next power must add a direction, or the preceding space would be invariant under both maps. Hence the next space adds only the span of $`A^a C^{D-1}v`$ over $`a\ge0`$. These new vectors pair to zero among themselves because for $`w=C^{D-1}v`$,

```math
\Omega(A^a w,A^b w)
=\Omega(w,A^{a+b}w)=0 .
```

The last equality uses self-adjointness and antisymmetry. Together with the preceding orthogonality this makes $`U_{D-1}`$ isotropic, of dimension at most $`D`$. Strict growth forces equality. The same power argument now gives the spanning list through $`C^{D-1}v`$. Both blocks of $`C`$ satisfy the same degree-$`D`$ characteristic polynomial. Cayley–Hamilton makes this space invariant under $`C`$, a contradiction.

## A chain that attains the bound

Use the [reset instrument](sources.md#a-pair-of-physical-operations) on coordinates numbered zero to $`D-1`$, with new matrices. Let $`a=D-2`$ and $`c=D-1`$.

* Give $`V`$ unit edges in both directions between neighbors on the chain $`0,1,\ldots,a`$, and one additional directed edge from $`c`$ to $`a`$.
* Give $`S`$ only the two unit edges linking $`a`$ and $`c`$.

All other entries vanish. The squared Frobenius norms of $`S\pm V`$ are at most $`2a+5`$. Taking $`0\lt\delta\le1/(2s\sqrt{2a+5})`$, with $`s=d`$ or $`m`$, gives the same positivity and relaxation guarantees as before. Write $`P`$ for the reset. Then $`J=[P+\delta(S+V)]/2`$ and $`L=P+\delta S-I`$.

In the difference between the forward product and the one with every $`J`$ transposed, telescope one insertion at a time. The free evolution is symmetric. The defect $`J-J^{\mathsf T}`$ acts only on $`a,c`$. Each side needs at least $`a`$ insertions to travel from coordinate zero to this pair, because the free evolution cannot move along the chain. Therefore orders below $`2a+1`$ agree.

At equality only the central defect can contribute. Each step along the chain carries $`\delta/2`$. On the final pair the free propagator is an exponential decay times a matrix with diagonal $`\cosh(\delta s_i)`$ and off-diagonal $`\sinh(\delta s_i)`$. Writing $`\tau=s_a`$ and $`\sigma=s_{a+1}`$ for the gaps just before and after the central insertion, we obtain

```math
f_{2a+1}-f_{2a+1}^{\mathrm R}
=e^{-\sum_i s_i}
 \left(\frac{\delta}{2}\right)^{2a+1}
 \sinh\!\big(\delta(\tau-\sigma)\big).
```

The sign follows from the positive entry in row $`a`$, column $`c`$ of the defect. This proves sharpness.

## Seeing the difference with two totals

Take two equal windows of small length $`t`$. Compare the expectations of $`(N_1)_{a+1}(N_2)_a`$ forward and backward, where parentheses denote falling factorials. Integrate the density difference with $`a+1`$ ordered points in the first window and $`a`$ in the second, including their factorial multiplicities. Equivalently, average the difference over independent uniform order statistics in each window and multiply by $`t^{2a+1}`$.

The mean of the last interior gap $`\tau`$ in the first window is $`t/(a+2)`$ by exchangeability of uniform spacings. The crossing gap $`\sigma`$ has mean $`t/(a+2)+t/(a+1)`$. The expectation difference is therefore

```math
-\left(\frac{\delta}{2}\right)^{2a+1}
 \frac{\delta\,t^{2a+2}}{a+1}
+O(t^{2a+3}) .
```

This is nonzero for sufficiently small fixed widths. Thus the largest possible loss exponent already appears with the smallest possible number of distinguishing windows.

Finally, for any fixed irreversible source a nonzero factorial measure difference is nonzero on some rectangle of time intervals. Refining all interval endpoints into one partition produces a nonzero count factorial moment of that order. This justifies the finite-partition assertion in the theorem. The partition attaining the best loss exponent need not be the coarsest one revealing any asymmetry.

For the chain, the same two-window factorial statistic can be averaged over [one uninterrupted record](uninterrupted.md#achievability-without-restarts). In quantum dimension three, the chain length parameter is seven. Counting eight selected events before each boundary and seven after it gives the sharp duration exponents 15 and 30 at zero and fixed positive background, respectively.
