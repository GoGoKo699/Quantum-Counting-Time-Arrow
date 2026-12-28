# Comparing two stationary counters

[Overview](../README.md) · [Counting equation](model.md) · [Window bound](window-bound.md)

Can two counters give the same statistics on short records yet disagree later? Here the two sources need not be reversals of one another. This matters when comparing a thermodynamic model with another candidate for the same observations.

## Two windows suffice in four states

**Comparison theorem.** Let the two stationary sources have a total of N real linear coordinates in the [counting equation](model.md#the-counting-equation). If they agree on one window and first disagree at window number B + 1, then

```math
N\ge 3B+3.
```

In particular, two four-state Markov counters agree on the entire record if their joint counts agree for every pair of adjacent windows. This includes stationary four-level Davies systems with distinct energies and all nonzero-frequency jumps counted together. The conditional state stays diagonal, so each candidate uses four coordinates. General four-level quantum sources can require sixteen coordinates each.

**Proof.** Form the block diagonal pencil of the two sources. Stack their stationary columns into q and subtract their normalization rows in the output, so that

```math
A(u)=L+(u-1)J,\quad A(1)q=0,\quad
\ell L=0,\quad \ell q=0 .
```

Here L and J are the direct sums. Use the [growth lemma](window-bound.md#a-growth-lemma-for-one-counting-variable), with $`X_0`$ spanned by q and $`X_i`$ generated from the preceding space by arbitrary powers at a single field per step. If equality holds through B windows, the row $`\ell`$ kills $`X_B`$. A later discrepancy requires strict growth through step B + 1. Thus the space at step B has dimension at least 1 + 3B.

A second row also kills this space. On a generating product extend the final power by one at its original field. Since $`\ell A(u)=(u-1)\ell J`$, the resulting identity at fields strictly between zero and one says $`\ell J`$ annihilates the original product. This includes the empty product by allowing zero powers. If the two rows were proportional, $`\ell`$ would be a common left eigenrow of all pencils and every product would give zero. Consequently the space has codimension at least two.

The two-window maximum is attained. A directed three-state cycle with exit rates 1, 2 and 3 and its stationary reverse have the same one-window totals. An ordered jump between rate classes has positive weight in just one direction, as shown below. Splitting one state into two copies with arrivals divided equally, identical departures and no jumps between the copies gives four states. This sharpness example is for general counters.

## What can be recovered without marks?

Count every state change and no self-arrivals in a stationary chain. Use a column generator Q, stationary column p, diagonal matrix R of exit rates and off-diagonal jump matrix J. Thus $`Q=J-R`$ and $`M(u)=uJ-R`$. For a rate a let $`P_a`$ select its states. Write $`\mathbf 1`$ for the all-ones column.

The zero-count probability at duration t is

```math
Z(t)=\sum_a w_a e^{-at},\qquad
w_a=\mathbf 1^T P_a p .
```

With positive stationary weights this identifies every distinct rate and the mass of its class by independence of exponentials. For an ordered sequence of classes the following scalar is also determined.

```math
W(a_0,\ldots,a_k)=
\mathbf 1^T P_{a_k}J P_{a_{k-1}}\cdots J P_{a_0}p .
```

For k = 0 take just the class mass. Alternate empty intervals of independent lengths with k short intervals, each required to contain exactly one click. Divide by the product of the short lengths and take them to zero. In the resulting product each empty interval acts by $`e^{-Rt}`$ and each short one by J. Independence of the exponentials in the separate lengths identifies the displayed coefficients. Conversely these coefficients determine every such density and every joint law by integration over event times. Equality through two windows already implies equality in this thought experiment for two four-state chains. No hidden labels are supplied to the detector.

- For distinct exits, divide $`W(a,b)`$ by $`w_a`$ to recover the rate from a to b. In a calibrated thermal device the larger of the two opposite rates points downhill. Their comparisons sort all levels when every edge is active.
- For a pair at one rate, let x and y be its two internal rates. Then $`W(a,a,a)=w_a xy`$ because the internal jump matrix squares to xy times the identity. Also $`W(a,a)`$ is the sum of the two stationary internal flows.
- With all exits equal to a, the trace row is a left eigenrow of every pencil with eigenvalue $`(u-1)a`$. The record is homogeneous Poisson, regardless of the post-click state.

## A triple and a singleton

Suppose a is the exit rate at just one state i and b is the common rate elsewhere. Take a and b with those multiplicities fixed. **One-window laws suffice** in this case. The exact information beyond the rates is the stationary mass at i and its return function

```math
C(s)=(e^{sQ})_{ii}.
```

Indeed, with $`P=e_i e_i^T`$, remove the scalar factor $`e^{(u-1)bt}`$ from the generating function. The remaining expression is

```math
\mathbf 1^T e^{s(Q+zP)}p,\qquad
s=ut,\qquad z=(u-1)(a-b)/u .
```

By varying the duration and field we know it at every positive s and on an open interval of z ending at zero. The coefficients of z and its square follow by inserting P once and twice at ordered times. They are

```math
s p_i,\qquad p_i\int_0^s(s-v)C(v)\,dv .
```

Two derivatives of the second coefficient recover $`p_i C(s)`$. Conversely a product with any positive number of insertions reduces to $`p_i`$ times a product of returns between successive insertions, since $`P e^{vQ}P=C(v)P`$. This applies across window boundaries as well. The expansion converges absolutely for every finite schedule. It also shows that the record in this case is reversible, even if hidden flows circulate.

For an exact finite comparison after the positive masses match, test $`(Q^k)_{ii}`$ for k from zero through seven against the corresponding numbers for the other singleton. Cayley–Hamilton on the eight-dimensional direct sum supplies every later power. The two singleton labels may differ.

## What this says about heat

The [thermal application](https://github.com/GoGoKo699/Quantum-Heat-Current-Reconstruction) combines a separate one-lag channel measurement with these stationary data. The channel supplies the populations in the physical energy basis. A prepared-and-measured run is never paired with a click history. The rate classes and their internal weights resolve a heat ambiguity for the four-level calibration with energies 0, 1, 3, 7 and inverse temperatures h and 2h, with edges 01 and 02 coupled to the colder bath and all others hot. Reversibility alone gives no heat value.
