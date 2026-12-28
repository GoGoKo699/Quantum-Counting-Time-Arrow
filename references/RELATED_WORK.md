# What the earlier results establish

[Overview](../README.md) · [Bibliography](references.bib) · [Model](../science/model.md)

## Comparing different sources

The [two-source theorem](../science/comparing-counters.md) uses the existing growth lemma with two independent output constraints. The [four-level heat example](https://github.com/GoGoKo699/Quantum-Heat-Current-Reconstruction/blob/92b08fbfae323f25b4e5dd65796b458f6bd1e7ce/science/resonance.md) supplies the thermal calibration and the collision at a fixed lag. That example originally measures the system only. Adding a separate stationary count experiment changes the data. The thermal project treats bath assignments and current identification. This project derives the window bound and the information retained when exits coincide.

## Time asymmetry in a single stream

[Koch and colleagues](https://doi.org/10.1103/PhysRevLett.107.023601) observed time asymmetry in three-photon correlations from a strongly driven atom–cavity system. This is a concrete example of the first order at which a stationary scalar record can differ from its reflection. The [factorial-order theorem](../science/moment-order.md) asks the converse question. How late can the first difference occur if only the size of the source is specified?

[Andersen, Neuts and Nielsen](https://doi.org/10.1081/STM-120034131) develop time reversal for Markovian arrival processes. See also Nielsen's [account, pp. 37–39, Theorems 9, 11 and 15 and Corollaries 10 and 12](https://backend.orbit.dtu.dk/ws/files/60557791/Bo_Friis_Nielsen_Doctoral_Thesis.pdf). A single interval count and second-order descriptors agree under reversal. Two-state stationary arrival processes are reversible. We build on those facts by asking about complete joint distributions with any number of adjacent intervals of freely chosen lengths. Two intervals already test moments of orders higher than two.

The [classical cost of quantum clicks](https://github.com/GoGoKo699/Classical-Cost-of-Quantum-Clicks/blob/82deada890ddf65f4a7d2a98a2e98c72db6aeba6/science/reversal.md) concerns hidden dissipation needed to simulate a reversible waiting-time record. Here the object being tested is the output law itself. The distinction is essential. Our unconditional generator can be self-adjoint even though selecting one group of jumps produces a directional record.

## Which part of the counting equation is new?

The tilted generator is standard. [Landi and colleagues](https://arxiv.org/abs/2303.04270), Section IV.A, equations (114)–(116), describe weighting the counted jumps. [Van Handel](https://arxiv.org/pdf/0709.2216), Lemma 5.10 and Proposition 5.11, gives the successive counting-field propagators for a counting observation and the associated invariant observable space. Summing the observed jump contributions permits several unresolved channels. We retain this linear description and track how fast the accessible space can grow **per window**.

[Riechers and Elliott](https://arxiv.org/pdf/2509.03004), Theorem 1 and Corollary 1, compare quantum hidden Markov models using word probabilities. For maximum Hilbert dimension d their general sufficient word length is 2d² − 1. The usual linear-span argument would also give a coarse bound for the two copies of our continuous-time representation. It does not use the powers available at each fixed counting field. The [growth lemma](../science/window-bound.md#a-growth-lemma-for-one-counting-variable) uses that restriction, and an alternating form specific to reflection settles the last two possible dimensions. The [physical realization](../science/sources.md) proves necessity.

[Hübener, Mari and Eisert](https://arxiv.org/pdf/1207.6537), Theorem 1, recover higher correlations of generic translation-invariant matrix product states from a finite order determined by visible poles. The present question concerns one scalar observable, allows degeneracies and compares the process only to its reverse. The longest possible delay in correlation order and the largest required number of windows have different sharp values.

## Poisson agreement and losses

Szász already constructed non-Poisson processes with independent Poisson counts on any prescribed number of arbitrary disjoint intervals. This attribution follows [Moran, p. 269](https://doi.org/10.1007/BF00534778), who also gives a spatial construction. The disjoint-interval condition is stronger than adjacency. The [Poisson example](../science/poisson.md) addresses a separate restriction by finding the exact memory cost in stationary, finite-dimensional Markov sources and exhibiting the first asymmetric window law. Ignored gaps count toward the window budget.

[Quantum Waiting-Time Aliasing](https://github.com/GoGoKo699/Quantum-Waiting-Time-Aliasing/blob/e26c00b483f778496be1815f2011505a9f0875f8/science/clock-windows.md) charges classical memory for reproducing a particular two-sign record on a fixed clock. Its unsigned arrivals are Poisson. [Quantum Fluorescence Markov Cost](https://github.com/GoGoKo699/Quantum-Fluorescence-Markov-Cost/blob/580e9cdae2f4ce23fe3589897c292e1b95887956/science/full-period-bins.md) bins elapsed renewal gaps. Here the windows are contiguous on an external clock and the click carries no sign.

[Last and Penrose](https://stoch.math.kit.edu/img/Last/lastpenrose2017.pdf), Chapters 4 and 5, give the point-process background on factorial measures, Janossy measures and thinning. The [statistical result](../science/loss.md) uses those objects to bound information even with every surviving time recorded. It identifies the effect of the first distinguishing order on trials, including a background rate that can change with efficiency.

These comparisons delimit the contributions relative to the works above. They do not establish exhaustive priority.
