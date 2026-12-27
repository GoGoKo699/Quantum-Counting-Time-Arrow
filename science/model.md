# Which direction is the record playing?

[Overview](../README.md) · [Window bound](window-bound.md) · [Sharp examples](sources.md) · [Detection cost](loss.md)

A stationary counter logs a list of click times. Someone hands us the list, possibly reflected about the midpoint of the recording. We can keep only the number of clicks in each of several consecutive windows. How many windows are needed before a difference between the two **probability laws** can appear?

## The observation

For widths $`t_1,\ldots,t_n\gt0`$ let $`N_i`$ count all recorded events in window $`i`$. Set $`T=\sum_i t_i`$ and define the probability generating function

```math
G(\mathbf u;\mathbf t)
=\mathbb E\!\left[\prod_{i=1}^n u_i^{N_i}\right],
\qquad 0\le u_i\le 1 .
```

We take $`0^0=1`$. Each product is a bounded statistic computed after the run. Changing its arguments requires no physical control. The reversed record has generating function

```math
G^{\mathrm R}(\mathbf u;\mathbf t)
=G((u_n,\ldots,u_1);(t_n,\ldots,t_1)).
```

Reverse both lists. A one-second window followed by a two-second window becomes a two-second window followed by a one-second window. Reversing only the reports can make even homogeneous Poisson counts appear asymmetric.

We say a record **agrees through B windows** when the functions agree for every list of at most $`B`$ positive widths and all arguments. One window always agrees. A gap counts as a window with argument one. We minimize the distinguishing number over the window design. We count every trial, without conditioning on an arrival, a particular number of clicks or any hidden transition.

All finite partitions together determine the point process law. Counts on intervals with rational endpoints determine a locally finite counting measure, and any finite set of those counts can be recovered from a common partition. Thus symmetry on every finite list is precisely reversibility of the observed record.

## Two physical realizations

Use columns for states. Write $`r`$ for a stationary state, $`\ell`$ for the normalization row, $`L`$ for the unconditional generator and $`J`$ for the counted jump map. In each case

```math
Lr=0,\qquad \ell L=0,\qquad \ell r=1 .
```

**Quantum source.** Take time-independent Lindblad dynamics on a system of Hilbert dimension $`d`$. In units with $`\hbar=1`$ write

```math
\begin{aligned}
L(\rho)&=-i[H,\rho]+\sum_a C_a\rho C_a^\dagger
  -\tfrac12\{K,\rho\},\\
K&=\sum_a C_a^\dagger C_a,\\
J(\rho)&=\sum_{a\in\mathcal C} C_a\rho C_a^\dagger .
\end{aligned}
```

Every jump with index in $`\mathcal C`$ gives one indistinguishable click. Others are silent. The examples use unresolved groups of transitions. A detector restricted to a single Kraus operator defines a narrower class. In an orthonormal Hermitian basis the maps are real matrices of size $`D=d^2`$, the state is a density matrix in coordinates and $`\ell`$ takes its trace. The trace coordinate matters because counting can change the weight of a conditional state.

**Classical source.** A Markov arrival process has $`m`$ persistent states, a nonnegative arrival matrix $`J`$, and a no-arrival matrix $`L-J`$ with nonnegative off-diagonal entries. The column sums of $`L`$ vanish. Self-arrivals are allowed. Now $`D=m`$ and $`\ell`$ sums coordinates. A click may change the hidden state.

These finite-rate processes are simple and nonexplosive. The upper bounds require neither a unique stationary state nor a minimum relaxation rate.

## The counting equation

In time $`dt`$, the no-click term is $`I+(L-J)dt`$ to first order. A click contributes $`Jdt`$, weighted by $`u`$. Two or more clicks have probability of second order. Iteration gives

```math
\begin{aligned}
M(u)&=L+(u-1)J,\\
G(\mathbf u;\mathbf t)
&=\ell e^{t_nM(u_n)}\cdots e^{t_1M(u_1)}r .
\end{aligned}
```

This is the [usual counting-field equation](../references/RELATED_WORK.md). The generator depends affinely on a single argument held fixed throughout each window. Resolving several different marks would change the problem.

The mean intensity is $`\lambda=\ell Jr`$. The stronger Poisson comparison asks whether the entire generating function agrees with

```math
\exp\!\left(\lambda\sum_i t_i(u_i-1)\right).
```

A stationary mixture of two different constant rates is reversible but has positively correlated counts. Hence the [two sharp bounds](window-bound.md) serve different purposes.

## Finding a witness from exact matrices

For each additional window propagate a basis by powers of the counting matrix of orders zero through $`D-1`$. At order $`a`$, use $`a+1`$ distinct fields to span the polynomial coefficients by interpolation. For reversal the transpose block has the same characteristic polynomial, so Cayley–Hamilton gives that same power bound in the doubled representation. Retain independent columns together with the words that produce them. Test the output functional in the [proof](window-bound.md). For comparison with Poisson one can instead append the one-dimensional Poisson generator as a direct summand, subtract the two outputs and allow one more power.

A distinguishing word makes the difference an analytic function of widths that is not identically zero. Find its first nonzero homogeneous Taylor term at the selected fields. Some positive rational vector makes this polynomial nonzero. Scaling that vector by a sufficiently small common factor gives a distinguishing schedule. The procedure assumes exact matrices and gives no uniform statistical margin. [Detection cost](loss.md) treats independent runs separately.
