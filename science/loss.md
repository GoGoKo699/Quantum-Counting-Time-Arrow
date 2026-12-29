# What low efficiency costs

Short sequences of count windows can agree exactly in both time directions. This agreement limits how much information survives independent losses, even if the detector keeps every surviving timestamp.

The [uninterrupted-record theorem](uninterrupted.md) gives the corresponding duration bound for a single run of a primitive source. The proof here allows nonmixing sources with fresh independent starts.

## Fixed-horizon testing theorem

Take a stationary simple point process with one recorded channel. Each trial starts independently in stationarity and lasts a fixed time $`T\gt0`$. The equally likely hypotheses are the forward law and the law obtained by reflecting all times about $`T/2`$. The direction stays the same across trials. Retain each event independently with probability $`\eta`$ and independently add homogeneous Poisson dark counts of rate $`\gamma`$.

Assume a conditional jump intensity bounded by $`R\lt\infty`$. The proof needs only the resulting bound $`f_m\le R^m`$ on the factorial moment densities defined below. This includes the [finite-memory model](model.md).

Suppose forward and reverse count laws agree on every list of at most $`B\ge1`$ adjacent windows with arbitrary positive widths. Put $`q=B+2`$. For any fixed target error strictly between zero and one half, even an observer retaining the full timestamps needs at least

```math
\Omega\!\left(\frac{(\eta+\gamma)^q}{\eta^{2q}}\right)
```

independent trials as $`\eta\downarrow0`$. Rates are expressed in fixed time units. Constants may depend on the source, $`T`$, $`B`$, the target error and a fixed finite upper bound on $`\gamma`$. The bound holds uniformly as the dark rate varies within that range.

If one prescribed partition of the trial has a nonzero difference of a joint factorial moment of total order $`q`$, its counts alone attain the matching upper bound. Under this condition the trial costs are as follows.

| Dark counts | Independent trials |
| --- | --- |
| Absent or $`\gamma=O(\eta)`$ | $`\Theta(\eta^{-q})`$ |
| $`\gamma/\eta\to\infty`$, with bounded rate | $`\Theta(\gamma^q\eta^{-2q})`$ |
| Fixed positive rate | $`\Theta(\eta^{-2q})`$ |

These constants need not be uniform as the number of windows grows. A source can also have a higher first distinguishing moment or be exactly reversible.

## Why the first possible moment has order B + 2

For a count $`N`$, let $`(N)_j=N(N-1)\cdots(N-j+1)`$ and $`(N)_0=1`$. For any partition into $`k`$ adjacent windows, write $`F(u_1,\ldots,u_k)`$ for the forward probability generating function minus its reverse. Derivatives at all arguments one are differences of joint factorial moments. The generating functions are entire by the density bound below.

Set $`u_0=u_{k+1}=1`$ and let

```math
y_j=u_j-u_{j+1}\quad(0\le j\le k),
\qquad \sum_{j=0}^k y_j=0.
```

The function $`F`$ vanishes whenever at most $`B+1`$ of these differences are nonzero. Indeed, discard leading and trailing windows with field one. Stationarity permits the remaining segment to start at zero in either direction. Merge adjacent windows sharing the same field. The exterior and interior changes then leave at most $`B`$ runs, counting any interior run with field one. Equality on each pattern of runs extends to complex fields by analyticity.

Eliminate $`y_k`$ using the zero sum. If at most $`B`$ free coordinates are nonzero, the restriction vanishes identically. Thus every nonzero Taylor monomial must involve at least $`B+1`$ distinct free coordinates. At total degree $`B+1`$ only squarefree monomials could survive. Choose any set of that size, set all other coordinates to zero and require the chosen ones to sum to zero. This also sets $`y_k=0`$. The function vanishes along every such ray. The only possible term of degree $`B+1`$ on this set is the product of the chosen coordinates. Their sum can vanish with all of them nonzero, so its coefficient vanishes too.

The change of variables is invertible on the zero-sum hyperplane. Thus the expansion in $`u_i-1`$ starts no earlier than degree $`q`$ on every partition.

## From count moments to the full point record

The factorial moment measure of order $`m`$ integrates a test function by summing it over ordered tuples of $`m`$ distinct events and taking expectation. Write $`f_m`$ for its symmetric density on $`[0,T]^m`$, with $`f_0=1`$. Rectangles formed from cells of one common partition integrate to products of falling factorials in expectation, with the order in each cell given by the number of coordinate intervals equal to that cell. Refinement covers all rectangles whose sides are time intervals. These determine the measures. Consequently

```math
f_m^{\mathrm{F}}=f_m^{\mathrm{R}}
\quad\text{almost everywhere for }m\lt q.
```

To verify the density bound, order the event times. For a nonnegative test function the conditional intensity formula replaces the sum over the last selected event by a time integral with weight at most $`R`$. Iterating over the remaining events gives domination by $`R^m`$ times Lebesgue measure on the ordered simplex. Symmetrization gives the claimed bound up to null sets. Reflection preserves it. In the quantum model one can also insert $`J`$ at the selected times and evolve by the trace-preserving semigroup between them. Each insertion increases the trace by a factor at most $`R=\|J^*(I_d)\|_\infty`$ on positive inputs.

In particular $`\mathbb E (N_T)_m\le (RT)^m`$. Expanding $`(1+s)^{N_T}`$ for positive $`s`$ proves the required exponential integrability.

## Bounds with all timestamps retained

After independent thinning let $`j_n`$ be the Janossy density. This describes exactly $`n`$ retained events at the specified times and no others, integrated over the cube with measure $`dt_1\cdots dt_n/n!`$. Include the empty record at $`n=0`$. Before adding dark counts, inclusion and exclusion give

```math
j_n(t)=\sum_{l\ge0}\frac{(-1)^l\eta^{n+l}}{l!}
 \int_{[0,T]^l} f_{n+l}(t,s)\,ds .
```

Indeed, choose $`n`$ distinct retained events. For the remaining $`N_T-n`$ events expand the probability $`(1-\eta)^{N_T-n}`$ that all are lost. The density bound makes the series absolutely integrable. With $`\Delta`$ denoting the forward minus reverse difference, cancellation of orders below $`q`$ gives

```math
|\Delta j_n|\le 2e^{RT}R^n\eta^{\max(n,q)} .
```

Integrating and summing bounds the total variation distance by $`O(\eta^q)`$. Adding the same independent dark process to either law cannot increase it.

For probability densities $`p,s`$ let $`H^2=1-\int\sqrt{ps}`$ be the squared Hellinger distance. Since $`H^2\le\mathrm{TV}`$, this already proves

```math
H^2=O\!\left(\frac{\eta^{2q}}{(\eta+\gamma)^q}\right)
```

when $`\gamma\le\eta`$. To handle larger backgrounds, denote the observed Janossy densities by $`j_n^{\mathrm{obs}}`$. Assign each subset of the observed times to the signal and the rest to the independent dark process. For $`\eta\le\gamma\le1`$ this gives

```math
\begin{aligned}
|\Delta j_n^{\mathrm{obs}}|
&\le 2e^{RT}\sum_{l=0}^n \binom{n}{l}
   R^l\gamma^{n-l}\eta^{\max(l,q)}\\
&\le 2e^{RT}(1+R)^n
  \eta^q\gamma^{\max(n-q,0)}.
\end{aligned}
```

The second inequality uses $`\eta^{l-q}\le\gamma^{l-q}`$ for $`l\gt q`$. The reverse density is bounded below by the contribution in which all recorded events came from the background,

```math
j_n^{\mathrm{obs,R}}\ge e^{-\gamma T}\gamma^n
\,\mathbb E(1-\eta)^{N_T}\ge c\,\gamma^n .
```

Here $`c\gt0`$ can be chosen uniformly for small $`\eta`$ and bounded $`\gamma`$, since the chance of retaining at least one true click is at most $`\eta RT`$. Bound the squared Hellinger distance by the chi-squared divergence, the integral of the squared density difference divided by the reverse density. Each term uses

```math
2\max(n-q,0)-n\ge -q.
```

The remaining series is bounded by a constant times $`\sum_n(1+R)^{2n}T^n/n!`$. This yields $`O(\eta^{2q}\gamma^{-q})`$. For dark rates above one up to a fixed ceiling $`\Gamma`$, the first inequality instead gives $`2e^{RT}(\Gamma+R)^n\eta^q`$ and the denominator is at least $`c`$. This proves the same uniform bound after adjusting the constant.

## When a prescribed count schedule attains the bound

Suppose the generating function difference on that partition has a nonzero homogeneous term $`P_q`$ of degree $`q`$ in the fields measured from one. With $`\mathbf{1}`$ denoting the vector of ones, the observed difference is

```math
\begin{aligned}
F_{\mathrm{obs}}(u)
&=e^{\gamma\sum_i t_i(u_i-1)}
 F(\mathbf{1}+\eta(u-\mathbf{1}))\\
&=e^{\gamma\sum_i t_i(u_i-1)}
 \eta^q\big[P_q(u-\mathbf{1})+O(\eta)\big].
\end{aligned}
```

The remainder is uniform on bounded complex sets, so the expansion holds coefficient by coefficient as well. Choose a monomial $`u^\alpha`$ of degree $`q`$ with nonzero coefficient in $`P_q(u)`$. The coefficient is unchanged in $`P_q(u-\mathbf{1})`$. As $`(\eta,\gamma)\to(0,0)`$ the event of observing exactly count vector $`\alpha`$ therefore has probability difference at least $`c_1\eta^q`$ in magnitude, for some $`c_1\gt0`$. Under either hypothesis its probability is at most

```math
\frac{\mathbb E(N_T^{\mathrm{obs}})_q}{q!}
\le \frac{[(\eta R+\gamma)T]^q}{q!}.
```

The last inequality follows by splitting the ordered tuples between retained signal and dark events. For probabilities $`p,s`$ of this event, the squared Hellinger distance is at least $`(p-s)^2/[4(p+s)]`$, by grouping the data into the event and its complement. This matches the timestamp bound for all sufficiently small $`\eta,\gamma`$.

For dark rates bounded away from zero, choose a fixed $`u`$ strictly inside the unit cube with $`P_q(u-\mathbf{1})\ne0`$. The bounded statistic $`\prod_i u_i^{N_i^{\mathrm{obs}}}`$ has expectation gap at least a constant times $`\eta^q`$. This lower bounds total variation, so $`\mathrm{TV}\le\sqrt{2H^2}`$ gives the required Hellinger lower bound in this range too.

Finally the Hellinger affinity $`1-H^2`$ multiplies across independent trials. The error of the optimal equal-prior test is $`(1-\mathrm{TV})/2`$. For $`n`$ trials the squared distance is $`1-(1-H^2)^n`$. If $`nH^2`$ is small then total variation is at most $`\sqrt{2nH^2}`$. If it is large then the optimal error is at most $`e^{-nH^2}/2`$. Together these give the stated trial costs. The lower bound covers all processing of a fixed-horizon timestamp record, including choices of bin boundaries made from the record itself.

## Applying the criterion

The [Poisson family](poisson.md#the-first-reversal-signal) has $`B`$ hidden adjacent windows. On $`B+1`$ windows of widths $`(2,1,\ldots,1)`$ the alternating-field difference has first nonzero power $`\eta^{B+2}`$. This is precisely a nonzero homogeneous term on that schedule. For example, when $`B=2`$ a qutrit can require order $`\eta^{-4}`$ trials without dark counts and order $`\eta^{-8}`$ at fixed positive background.

The [sources that require every window](sources.md#what-survives-thinning) have a nonzero order-$`2k+1`$ term for sufficiently short equal widths. The [two-window chain](moment-order.md#seeing-the-difference-with-two-totals) can have a much later first signal.

More generally the proof from the Janossy expansion onward needs only equality of factorial densities below the chosen order. Thus one may replace $`B+2`$ by the actual first differing order $`q`$ throughout that argument. The [moment theorem](moment-order.md) proves existence of a matching finite partition for every irreversible source in the finite-dimensional model.

[Observation model](model.md) · [Return to the project](../README.md)
