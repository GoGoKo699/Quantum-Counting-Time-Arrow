# One uninterrupted record

[Observation model](model.md) · [Factorial order](moment-order.md) · [Independent trials](loss.md) · [Overview](../README.md)

A stationary counter runs once. Its internal state at the end of a window is the starting state for the next. Can a timestamp observer use the entire past to infer the direction of time faster than an experimenter who restarts the source?

## Duration theorem

Fix an irreversible [finite-dimensional counter](model.md#two-physical-realizations) in stationarity. Assume **primitive unconditional dynamics**. Concretely the stationary state $`r`$ is faithful, and for some $`C,c\gt0`$,

```math
\|e^{tL}-r\ell\|\le C e^{-ct}.
```

This includes an irreducible finite continuous-time classical chain. In the quantum model faithful means positive definite. We impose no lower bound on the click intensity conditional on the record.

Choose forward or backward playback once, with equal probabilities. Independently keep each click with efficiency $`\eta`$. Superpose an independent Poisson process of rate $`\gamma`$ with no mark identifying its origin. Work in fixed time units. Let $`q`$ be the [first order of unequal factorial moment densities](moment-order.md). For any fixed target error strictly between zero and one half, the minimum duration satisfies

```math
T_\star(\eta,\gamma)
=\Theta\!\left(\frac{(\eta+\gamma)^q}{\eta^{2q}}\right)
\qquad (\eta\downarrow0).
```

The constants are uniform for $`0\le\gamma\le\Gamma`$ with any fixed finite ceiling. They may depend on the source, time units, ceiling and error target. The source and detector parameters are known. The lower bound allows all timestamps. The upper bound uses counts on a fixed schedule repeated back to back, with no resets or discarded gaps.

For the [three-level chain](moment-order.md#a-chain-that-attains-the-bound), $`D=9`$ and $`q=15`$. Its uniform state is faithful. The reset construction has a gap of at least one half away from the scalar coordinate. Take a fixed short pair of equal windows and multiply the eighth falling factorial of the first count by the seventh of the second. The required duration scales as $`\eta^{-15}`$ without background and $`\eta^{-30}`$ with fixed positive background. The pair of windows is repeated throughout the record.

## A physical representation of the reverse law

For a map $`A`$ define its stationary reverse by

```math
A^{\rm R}=\mathcal S_r A^*\mathcal S_r^{-1},
\qquad \mathcal S_r(X)=r^{1/2}Xr^{1/2}.
```

The star is the trace adjoint. Classically use transpose and multiplication by the diagonal matrix of stationary probabilities. This transformation reverses products and preserves complete positivity of maps, or positivity in the classical case. The identities $`\mathcal S_r(I)=r`$ and $`\ell\mathcal S_r(X)=\mathrm{Tr}(rX)`$ show that stationary scalar weights of products equal the weights of reversed products of the transformed maps. In particular $`L^{\rm R}`$ generates a trace-preserving semigroup fixing $`r`$ with the same exponential relaxation, up to constants.

The observed event map and no-event generator are

```math
B=\eta J+\gamma I,\qquad H=L-B,
```

where $`I`$ here denotes the identity map. The no-event evolution allows all missed jumps. Its positivity follows by adding $`(1-\eta)J`$ to the original no-click generator through the positive jump expansion, then multiplying by $`e^{-\gamma t}`$. Applying stationary reversal to the alternating products of $`B`$ and $`e^{tH}`$ gives exactly the reflected timestamp densities, including both exterior gaps. We can therefore run a forward and a reverse predictor on the same stream. The reverse construction represents playback without assuming thermodynamic time reversal.

## Achievability without restarts

By the [finite partition argument](moment-order.md#seeing-the-difference-with-two-totals), fix a block of length $`h\gt0`$, a partition and nonnegative integers $`\alpha_i`$ of sum $`q`$ for which the unthinned statistic

```math
Y=\prod_i (N_i)_{\alpha_i}
```

has a nonzero mean gap $`a`$. Here $`(n)_j=n(n-1)\cdots(n-j+1)`$ and $`(n)_0=1`$. Use this same statistic on the observed counts. Its gap is exactly $`a\eta^q`$. In expanding each falling factorial by assigning selected clicks to signal or background, every term with fewer than $`q`$ signal clicks cancels, and all $`q`$ selected true clicks survive with probability $`\eta^q`$.

Write $`z=\eta+\gamma`$. Uniformly over all starting states and either direction, the conditional intensity is at most $`Cz`$. Thus $`\mathbb E Y=O(z^q)`$ and $`\mathbb E Y^2=O(z^q)`$. Indeed the product of two tuple counts uses between $`q`$ and $`2q`$ distinct events according to their overlap. Each term has a bounded combinatorial factor times a factorial moment of the total block count, bounded at order $`i`$ by $`(Czh)^i`$. The range of $`z`$ is bounded.

Let $`K`$ be the block operation integrated against $`Y`$, so $`\ell K v`$ is the block mean from state $`v`$. Positivity and the uniform mean bound imply $`\|K\|=O(z^q)`$ on Hermitian inputs in trace norm, by positive and negative parts. Within each law use its own generator and block map. Stationarity gives, for $`j\ge1`$,

```math
\begin{aligned}
\mathrm{Cov}(Y_0,Y_j)
 &=\ell K(e^{(j-1)hL}-r\ell)Kr,\\
|\mathrm{Cov}(Y_0,Y_j)|
 &\le C z^{2q}e^{-c(j-1)h}.
\end{aligned}
```

Even adjacent blocks are covered. Hence the variance of the mean of $`m`$ blocks is at most $`Cz^q/m`$. Compare this mean with the midpoint of the two known expectations. Chebyshev's inequality attains the target error at $`m=O(z^q/\eta^{2q})`$. A trailing incomplete block can be ignored.

## Two predictors on the forward record

For the converse take expectations under the forward law. Denote the two normalized conditional states by $`v,w`$, initialized at $`r`$. Each expression indexed by $`w`$ uses the reversed maps. Before an event the true signal rate and the observed rate predicted from $`v`$ are

```math
m_v=\ell Jv,\qquad \lambda_v=\gamma+\eta m_v .
```

Upon observing a click the state changes to $`Bv/\lambda_v`$. Write $`G_v`$ for this new state minus $`v`$. Between events, normalize the no-event evolution to obtain the differential equation $`\dot v=Lv-\lambda_{v} G_{v}`$. Combining the two updates gives

```math
\begin{aligned}
dv&=Lv\,dt+G_v(dN-\lambda_v\,dt),\\
\lambda_v G_v&=\eta(Jv-m_v v).
\end{aligned}
```

Here $`N`$ counts observed events and the integrands use the pre-event state. The same formulas hold for $`w`$ with its own predicted rate and the **same** $`N`$. At zero predicted rate define the post-click state arbitrarily, for example as $`r`$. Positivity makes $`Bv=0`$ there, so the multiplied identity still holds. Both state increments have trace zero and norm at most two. This completion also defines the reverse predictor on histories to which it would assign zero probability.

## Why each missing correlation costs a factor

For $`j\ge0`$ let $`W_j`$ span **paired** real rows $`A=(A_F,A_R)`$. Start both components at $`\ell`$. Multiply on the right by any sequence of free propagators and at most $`j`$ jump maps, using the same durations and positions in the two components with their respective dynamics. No reversal of the probe word is needed since the second model already runs the reversed process.

These nested spaces are invariant under appending a paired free propagator $`E_s`$. Appending a paired jump takes $`W_j`$ into $`W_{j+1}`$. For $`j\lt q`$ the stationary evaluations of each row pair agree, since these are linear combinations of lower-order factorial densities. Exterior free evolution drops out. Coincident times follow by continuity from ordered positive gaps. Thus, with $`a_A=A_F r=A_R r`$,

```math
\|A E_s-a_A(\ell,\ell)\|
\le C e^{-cs}\|A\|.
```

Use the maximum of the two dual norms on actual rows. There is no dependence on how many words were used to express a row.

For $`p=1`$ or $`2`$ define

```math
\begin{aligned}
\delta_A(t)&=A_F v_t-A_R w_t,\\
d_j&=\sup_{t\ge0,\ A\in W_j,\ \|A\|\le1}
\|\delta_A(t)\|_{L^p(\mathrm F)} .
\end{aligned}
```

All these numbers are bounded by two. In particular $`\|m_v-m_w\|_p\le C d_1`$. For a unit pair in $`W_j`$ put

```math
g_v=A_F G_v,\qquad C_v=A_F Jv-m_v A_F v
```

and analogously for $`w`$. The jump identity yields

```math
\begin{aligned}
\lambda_v(g_v-g_w)
 &=\eta(C_v-C_w)+(\lambda_w-\lambda_v)g_w,\\
\|C_v-C_w\|_p
 &\le C(d_{j+1}+d_j+d_1).
\end{aligned}
```

Indeed the first term of the covariance uses the appended jump, and the product difference splits into a row discrepancy times a bounded rate and a rate discrepancy times a bounded row evaluation. Since $`d_j\le d_{j+1}`$, we obtain

```math
\begin{aligned}
\|\lambda_v(g_v-g_w)\|_p
 &\le C\eta(d_{j+1}+d_1),\\
\|(\lambda_v-\lambda_w)g_w\|_p
 &\le C\eta d_1 .
\end{aligned}
```

The factor $`\lambda_v`$ on the left is essential for small or zero background.

## Uniform bounds in time

Fix the final time $`t`$ and a unit pair in $`W_j`$ with $`1\le j\lt q`$. Propagate the rows from $`t`$ back to the integration time $`s`$ by $`E_{t-s}`$. Subtract the common stationary multiple of $`(\ell,\ell)`$ since the increments have trace zero. Use these centered rows in $`g_v(s),g_w(s)`$ below. They lie in $`W_j`$ and the two preceding estimates acquire a factor $`Ce^{-c(t-s)}`$. Variation of constants in the filter equations gives, with $`dM=dN-\lambda_v\,ds`$,

```math
\begin{aligned}
\delta_A(t)
&=\int_0^t(g_v-g_w)\,dM\\
&\quad-\int_0^t g_w(\lambda_v-\lambda_w)\,ds .
\end{aligned}
```

The initial discrepancy is zero. The process $`M`$ is a martingale under the forward law since $`\lambda_v`$ is the conditional click intensity. Its predictable quadratic variation is the integrated forward rate. Indeed each jump of $`M`$ has size one and the compensator is continuous, so its quadratic variation is $`N`$. All the integrands here are bounded on finite intervals.

**No background.** In $`L^1`$ the first integral has norm at most twice the integral of $`\mathbb E_{\rm F}[\lambda_v|g_v-g_w|]`$. This follows by taking absolute values separately for the count and compensator and using the intensity identity. Integrating the exponential bound for both terms yields

```math
d_j\le C\eta(d_{j+1}+d_1).
```

**Background at least as large as efficiency in fixed units.** Take $`\gamma\ge\eta`$ and $`p=2`$. The martingale isometry bounds the squared norm of the first integral by

```math
\begin{aligned}
&\int_0^t \mathbb E_{\rm F}[\lambda_v|g_v-g_w|^2]\,ds\\
&\le \frac{1}{\gamma}\int_0^t
 \|\lambda_v(g_v-g_w)\|_2^2\,ds\\
&\le C\frac{\eta^2}{\gamma}(d_{j+1}+d_1)^2 .
\end{aligned}
```

The drift costs at most $`C\eta d_1`$, which fits in the same order after taking the square root and using the fixed bound on $`\gamma`$. Thus $`d_j\le C(\eta/\sqrt\gamma)(d_{j+1}+d_1)`$.

In either case write $`u`$ for $`C\eta`$ or $`C\eta/\sqrt\gamma`$, respectively, with one constant valid for all $`j\lt q`$. Iterating gives

```math
d_1\le u^{q-1}d_q+(u+u^2+\cdots+u^{q-1})d_1 .
```

As $`u`$ goes to zero uniformly in its regime, the second term is absorbed. Hence $`d_1=O(u^{q-1})`$. This is where equality of the first $`q-1`$ stationary correlations limits what an arbitrarily long observed past can reveal.

## From prediction to testing

At zero background couple the two counting processes with common Poisson proposals at a constant rate dominating both intensities. Use the same uniform variable to decide acceptance in each process. Until the first disagreement they share a history, so the disagreement rate is $`|\lambda_v-\lambda_w|`$. Dropping the indicator of continued agreement gives

```math
\mathrm{TV}(\mathrm F_T,\mathrm R_T)
\le \int_0^T\mathbb E_{\rm F}|\lambda_v-\lambda_w|\,dt
\le CT\eta^q.
```

Adding the same independent dark process cannot increase this distance. This proves the needed lower duration bound throughout $`0\le\gamma\le\eta`$.

For $`\gamma\ge\eta`$ both predicted rates are bounded below by $`\gamma`$. The log likelihood ratio sums the log intensity ratios at arrivals and subtracts the integrated intensity difference, by multiplying conditional waiting-time densities including the final silence. Taking forward expectation gives the relative entropy in natural units,

```math
\begin{aligned}
&D(\mathrm F_T\|\mathrm R_T)\\
&=\int_0^T\mathbb E_{\rm F}
 \left[\lambda_v\ln\frac{\lambda_v}{\lambda_w}
 -\lambda_v+\lambda_w\right]dt\\
&\le \frac{1}{\gamma}\int_0^T
 \mathbb E_{\rm F}|\lambda_v-\lambda_w|^2 dt\\
&\le CT\,\frac{\eta^{2q}}{\gamma^q}.
\end{aligned}
```

The inequality uses $`\ln x\le x-1`$. Pinsker's inequality gives $`\mathrm{TV}\le\sqrt{D/2}`$. A fixed error below one half requires total variation bounded away from zero. In each regime $`\eta+\gamma`$ is within a factor two of the larger term. This completes the proof.

## Why relaxation matters

Let a hidden classical state run clockwise around three sites at unit transition rate. Give it Poisson self-click rates $`(0,1,2)`$ and initialize uniformly. With gaps in chronological order, the derivative of $`f_3(t,0)-f_3(0,t)`$ at zero is

```math
\frac13\sum_{i=0}^2 r_i r_{i+1}(r_{i+1}-r_i)
=\frac23,
```

where indices wrap around and $`r_i`$ here denotes a click rate. Now choose this counter once with probability 3/4 or its reverse with probability 1/4, keeping the chosen component forever. The third-order discrepancy is halved but remains nonzero. Reflection simply interchanges the mixture weights. Total variation can never exceed one half, so the error is at least one quarter however long the single run lasts. This stationary finite counter has two closed classes. Independent restarts would redraw the component and change the experiment.

[Guide to the statistical assumptions](../learning/COUNTING_BRIDGE.md) · [Sources](../references/RELATED_WORK.md)
