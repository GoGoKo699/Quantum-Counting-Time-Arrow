# How many counts reveal the arrow of time?

A detector records the clicks of a stationary quantum source. Someone plays the record forward or backward. Can you tell which, using only the totals in consecutive time windows?

**A three-level source can hide the direction in every five-window experiment. Six windows always suffice if the record has a direction at all.** A different three-level source needs only two windows, yet becomes much harder to distinguish as the detector loses clicks.

## How long must one source run?

**One uninterrupted run and repeated independent trials have the same scaling with detector efficiency.** For the three-level source with the weakest directional signal, a detector of efficiency $`\eta`$ needs time of order $`\eta^{-15}`$ without background clicks. At a fixed positive background rate the order rises to $`\eta^{-30}`$. This holds even if the detector saves every timestamp.

The [duration theorem](science/uninterrupted.md) applies when the unobserved dynamics relax exponentially to a unique full-rank stationary state. For the source above, take two short equal windows and count ordered selections of eight distinct events from the first and seven from the second. Repeat the two-window pattern without a break. Averaging that statistic attains the optimal order. [A stationary mixture](science/uninterrupted.md#why-relaxation-matters) shows what can fail without relaxation.

## Three ways to hide a direction

These are three different qutrit sources. Every trial counts. The last column gives the order of the duration of one run, or the number of independent fixed-duration trials, required for constant error as detection efficiency $`\eta`$ goes to zero with no background clicks.

| Source | Windows needed | First asymmetric correlation | Time or trials |
| --- | ---: | ---: | ---: |
| [Same laws forward and backward through five windows](science/sources.md) | 6 | 7th | $`\Theta(\eta^{-7})`$ |
| [Independent Poisson counts through two windows](science/poisson.md) | 3 | 4th | $`\Theta(\eta^{-4})`$ |
| [A long chain of hidden transitions](science/moment-order.md) | 2 | 15th | $`\Theta(\eta^{-15})`$ |

Keeping every surviving timestamp gives the same exponents. A fixed positive rate of independent Poisson background clicks **doubles** each exponent. Signal sizes can be tiny even before losses. These are statements about exact laws and low-efficiency scaling, with constants depending on the source.

## Sharp bounds

Write $`D=d^2`$ for a quantum source with $`d`$ levels, or $`D=m`$ for a classical Markov arrival process with $`m`$ states.

| What can be required in the worst case? | Sharp maximum |
| --- | ---: |
| Adjacent windows to see a direction of time | $`2\lfloor D/3\rfloor`$ |
| Adjacent windows to distinguish from Poisson counts of the same rate | $`\lfloor(D+1)/3\rfloor`$ |
| Order of the first asymmetric factorial moment density | $`2D-3`$ |

The first and third rows apply to irreversible records, possible for $`D\ge3`$. The second applies to non-Poisson records, possible for $`D\ge2`$. Window lengths may be chosen freely. Agreement through a given number of windows covers **every** choice of positive lengths and the entire joint count distribution.

The source evolves autonomously. A single detector pools the observed jumps into one stream. The constructions allow several physical transitions to produce the same click. They work even with a rapidly relaxing, self-adjoint unconditional generator. Reversing the observed list tests a property of the record. It does not measure heat production.

## Comparing two devices

[Two adjacent windows suffice](science/comparing-counters.md) to compare any two stationary four-state counters, allowing all choices of widths. When one exit rate belongs to a single state and the other to three, even one-window laws determine the entire record once those multiplicities are known.

[Quantum Heat Current Reconstruction](https://github.com/GoGoKo699/Quantum-Heat-Current-Reconstruction) supplies a four-level thermal example where the same sampled quantum channel hides two different currents. With a separate detector that pools all energy-changing jumps, even the probabilities of no clicks separate the example. The thermal analysis uses the rate classes recovered here to handle repeated exits at that calibration.

## Where the bounds come from

1. [Observation model](science/model.md) shows how a complete count distribution becomes a matrix product with one adjustable variable per window.
2. [Window bound](science/window-bound.md) proves that each additional hidden window consumes at least three new linear directions. An alternating form handles reversal.
3. [Sharp sources](science/sources.md) builds a counter with two routes that cancel unless a window boundary separates their steps. [Poisson examples](science/poisson.md) impose the stronger requirement of exact independent counts.
4. [First asymmetric moment](science/moment-order.md) counts click insertions instead of windows. [Detection cost](science/loss.md) relates their order to the information left after thinning, even with full timestamps.
5. [One uninterrupted record](science/uninterrupted.md) compares two conditional predictions on the same long history and proves that consecutive blocks attain the bound without restarts.

For a guided start, use the [counting bridge](learning/COUNTING_BRIDGE.md) and [30 milestones](learning/MILESTONES.md). See [related work](references/RELATED_WORK.md) for the distinction from earlier reversibility and identification results. The [reading guide](llms.txt) maps questions to proofs.

## Reproduce the checks

Run from the repository root with Python 3.10 or newer.

```sh
python -m pip install -r verification/requirements.txt
python verification/run_all.py
```

The [verification guide](verification/README.md) explains the exact integer calculations, physicality tests and finite-duration signals. The proofs establish the results beyond the tested dimensions.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
