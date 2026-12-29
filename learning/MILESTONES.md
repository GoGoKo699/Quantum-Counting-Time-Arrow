# Reading a click record in both directions

[Project overview](../README.md) · [Counting bridge](COUNTING_BRIDGE.md) · [Observation model](../science/model.md)

A detector stores totals for adjacent windows. How many totals must it preserve before a time direction can show up? How often would it have to repeat the experiment, or how long could it run without a restart?

The first ten milestones build a single model from a click, a hidden state and a choice of windows. The next twenty explain how memory limits both the number of windows and the order of the first distinguishing moment, how different sources attain those limits and what independent losses cost. The last step brings these together for a qutrit.

Section numbers point to the educational anchor, the [Landi, Kewming, Mitchison and Potts review, arXiv 2303.04270v5](https://arxiv.org/pdf/2303.04270). The [bridge](COUNTING_BRIDGE.md) translates its notation. The linked science sections carry the project's proofs.

## Background and preliminaries

### M01 · What does the detector save?

Start with a list of times. Replace it by the number of clicks in each window, retaining empty windows and every trial. This defines the data available for comparing probability laws.

Start here · II.C and II.D · [The observation](../science/model.md#the-observation)

### M02 · What changes when the recording runs backward?

Reflect the clicks about the recording midpoint. Pair each reversed count with its original width. This rules out a spurious direction caused by comparing unequal exposures.

Builds on M01 · [The observation](../science/model.md#the-observation)

### M03 · Where can a stationary source store information?

Separate the stationary state r from the state conditioned on past clicks. The average stays fixed while a click can change the chances of later events. This makes joint measurements worth studying.

Builds on M01 · II.A and II.C · [Two physical realizations](../science/model.md#two-physical-realizations)

### M04 · Which transitions make one click?

Group the recorded jump channels into the map J. Keep every transition in the unconditional generator L. This captures a detector that cannot identify the channel responsible for a click.

Builds on M03 · II.C and II.D.1 · [The counting equation](../science/model.md#the-counting-equation)

### M05 · Why count d² quantum coordinates?

Express a Hermitian state in real coordinates and retain its trace as the weight of a count history. Compare this with a column of m classical weights. Both give a linear representation of dimension D.

Builds on M03 and M04 · V.B and IV.A.3 · [Two physical realizations](../science/model.md#two-physical-realizations)

### M06 · What does a counting field measure?

Weight every click by u. A window containing N clicks contributes u raised to N. Averaging yields its probability generating function, whose coefficients give count probabilities. This converts observations into a scalar readout.

Builds on M01 and M04 · IV.A, equations (114)–(116) · [The counting equation](../science/model.md#the-counting-equation)

### M07 · How do adjacent windows share memory?

Propagate with M(u) = L + (u − 1)J in each window, keeping the previous output as the next input. Explain why equal neighboring fields merge and why an ignored interior interval still occupies a window.

Builds on M05 and M06 · IV.A · [The observation](../science/model.md#the-observation) and [the counting equation](../science/model.md#the-counting-equation)

### M08 · Why can pair correlations miss a direction?

Use stationarity and exchange of the two scalar factors to see why the autocorrelation is even in the lag. A joint count law also contains higher moments. This distinction permits an asymmetric two-window law.

Builds on M02 and M07 · III.A and III.D.1 · [First possible moment](../science/loss.md#why-the-first-possible-moment-has-order-b--2)

### M09 · Is every reversible record Poisson?

Consider a constant rate chosen at random once per run. Its mixture of Poisson laws is reversible, yet window counts share the unknown rate. This separates agreement under reversal from agreement with independent Poisson counts.

Builds on M03 and M07 · [Poisson comparison](../science/poisson.md#sharp-threshold)

### M10 · What would certify the whole record?

Combine stationarity, arbitrary positive widths and full joint distributions. Explain how a common refinement recovers counts on overlapping intervals and why testing a few equal widths cannot certify agreement through B windows.

Builds on M02 and M05–M09 · [The observation](../science/model.md#the-observation) and [the two theorems](../science/window-bound.md)

## Narrative and innovation

### M11 · How does a duration become a matrix power?

Differentiate the generating function in the window widths. A whole window contributes one power of a matrix at a single field. Analyticity connects a nonzero coefficient back to a real schedule.

Builds on M07 and M10 · [One field per window](../science/window-bound.md#one-window-is-an-arbitrary-power-at-one-field)

### M12 · What can one extra window reach?

Build Xᵢ from the columns reached in at most i windows. Taking zero powers retains earlier columns. An unchanged span is invariant under all later windows, so any delayed failure requires strict growth.

Builds on M11 · [Growth lemma](../science/window-bound.md#a-growth-lemma-for-one-counting-variable)

### M13 · Why do three new directions matter?

Pass to the quotient of consecutive spans. At a fixed field, newly reached directions cannot advance again at that same field. Trace how a hypothetical moving line forces a common image or common covector, ruling out growth by only one or two dimensions.

Builds on M12 · [Rank-one argument](../science/window-bound.md#a-growth-lemma-for-one-counting-variable)

### M14 · How many windows can look exactly Poisson?

Divide out the known Poisson generating function. The normalization row then kills every positive-degree product through B windows. Combine the starting column, three directions per hidden window and one final direction to obtain D ≥ 3B + 2 for a later failure.

Builds on M09 and M13 · [Poisson test](../science/window-bound.md#the-poisson-test-in-the-original-space)

### M15 · How can one product compare two time directions?

Propagate a second copy using transposed matrices. Pair the copies by an alternating form so that the scalar output subtracts the reversed coefficient. This turns a symmetry test into a reachability question.

Builds on M02 and M11–M13 · [Doubled space](../science/window-bound.md#reversal-in-a-doubled-space)

### M16 · Where does the second constraint on dimension come from?

Move factors across the pairing. Agreement through 2k windows forces every pair of columns reached in k windows to pair to zero. This isotropic space occupies at most half the doubled dimension.

Builds on M15 · [Dimension constraint](../science/window-bound.md#why-the-last-two-spare-dimensions-cannot-help)

### M17 · Why do the remaining dimensions fail to reveal a later signal?

Follow the alternating form induced on the last quotient. A nonzero rank-two pencil would trap all generic fixed-field directions in one hyperplane. Its vanishing closes an invariant space, directly or after adding one line. This yields at most 2⌊D/3⌋ windows.

Builds on M13 and M16 · [Alternating pencil](../science/window-bound.md#the-alternating-pencil-must-vanish) and [invariant space](../science/window-bound.md#closing-the-invariant-space)

### M18 · How can exact matrices produce a schedule?

Use finite powers, field interpolation and a basis of reachable columns to retain a distinguishing product. Choose a positive direction for the first nonzero width polynomial. This explains why the theorem is constructive when the source matrices are known exactly.

Apply the growth argument to two arbitrary four-state counters. Find the two independent output rows that would have to vanish on all columns reached through two windows. Then check why a single rate class gives Poisson arrivals in the all-jump model.

Builds on M11, M14 and M17 · [Comparing two counters](../science/comparing-counters.md) · [Finding a witness](../science/model.md#finding-a-witness-from-exact-matrices)

### M19 · Can signed coordinates describe positive operations?

Start with a uniform reset and perturb it in opposite ways for recorded and silent outcomes. Check positivity in physical coordinates or through the Choi matrix. This permits cancellation between coordinates while all event probabilities remain physical.

Builds on M04 and M05 · [Physical operations](../science/sources.md#a-pair-of-physical-operations)

### M20 · What makes a boundary necessary?

Track two routes across one diamond. Their weights sum to the difference of the two fields after transformation. In a single window they cancel at every duration. This converts a local cancellation into a demand for a boundary.

Builds on M07 and M19 · [Crossing a diamond](../science/sources.md#why-fewer-windows-cannot-work)

### M21 · Why does the return trip matter?

Count the outward and return crossings and the visit to the endpoint. Each uses a separate pair of steps. For k − 1 diamonds the direction needs 2k − 1 boundaries, even though the unconditional dynamics relaxes quickly.

Builds on M17 and M20 · [Hidden visits](../science/sources.md#why-fewer-windows-cannot-work)

### M22 · Which statistic attains the reversal bound?

Alternate fields zero and one half on 2k equal, sufficiently short windows. Relate the shortest contributing walk to a nonzero mean difference. Assign zero to trials with any occupied odd window and keep those trials in the average.

Builds on M18 and M21 · [Explicit experiment](../science/sources.md#an-explicit-distinguishing-experiment)

### M23 · How can a source mimic independent Poisson counts?

Follow the directed construction with B diamonds. Its invariant spans keep the last junction unreachable through B windows, leaving only the Poisson factor in the scalar component. This realizes the stricter comparison in M14.

Builds on M14, M19 and M20 · [Poisson source](../science/poisson.md#a-source-at-equality) and [invariant spans](../science/poisson.md#why-the-cancellations-survive-every-duration)

### M24 · Why make the first window longer?

For the Poisson family, reverse a schedule of widths 2, 1, …, 1. For odd B the field differences change the overall sign. For even B the unequal endpoint responses keep the signal from canceling. This shows sharpness in both cases.

Builds on M22 and M23 · [First reversal signal](../science/poisson.md#the-first-reversal-signal)

### M25 · How many clicks must a distinguishing moment involve?

Write the field changes including both exterior ends. Merging equal neighbors forces many changes. Their zero sum eliminates the last possible term of degree B + 1, so agreement through B windows forces the first distinguishing factorial order q to be at least B + 2.

Builds on M08, M10 and M11 · [Moment argument](../science/loss.md#why-the-first-possible-moment-has-order-b--2)

### M26 · How high can the first distinguishing order be?

Count selected distinct events instead of field changes. Explain why the largest possible q is 2D − 3 for D ≥ 3 and how two windows can already reveal it. Compare the family requiring the most windows, which has q = 2⌊D/3⌋ + 1.

Builds on M15, M22 and M25 · III.D.1 · [Factorial order](../science/moment-order.md) and [thinned source](../science/sources.md#what-survives-thinning)

### M27 · How does losing clicks limit every observer?

Refine the windows to recover densities of tuples of distinct events. Thin each event independently with efficiency η. Explain why equality below order q limits the information in a fixed-duration trial even when every surviving timestamp is retained.

Builds on M26 · II.D.1 · [From counts to timestamps](../science/loss.md#from-count-moments-to-the-full-point-record) and [timestamp bounds](../science/loss.md#bounds-with-all-timestamps-retained)

### M28 · Why do dark counts change the trial cost?

Allow independent Poisson background of bounded rate γ. Explain how an all-background record supplies a lower bound on the probability density. Combine this with multiplication of Hellinger affinity across independent runs to bound the required repetitions.

Builds on M27 · [Testing theorem](../science/loss.md#fixed-horizon-testing-theorem) and [timestamp bounds](../science/loss.md#bounds-with-all-timestamps-retained)

### M29 · When do window counts match the timestamp limit?

Find a nonzero order-q coefficient on one fixed schedule. Use a rare count pattern for weak background or a bounded generating statistic for background bounded away from zero. For one uninterrupted run, replace independent repetitions by consecutive blocks and explain how exponential relaxation controls the covariance of their factorial counts.

Builds on M22, M24 and M28 · [Thinned source](../science/sources.md#what-survives-thinning) and [matching tests](../science/loss.md#when-a-prescribed-count-schedule-attains-the-bound) · [Consecutive blocks](../science/uninterrupted.md#achievability-without-restarts)

### M30 · What could a qutrit detector actually establish?

Compare three nine-coordinate sources. One needs six windows and has a seventh-order signal. A second passes every two-window Poisson test and shows a fourth-order signal in three windows. A third reveals a fifteenth-order signal in only two windows. Explain why the last example needs the longest observation even with full timestamps. Connect the two predictors on a shared history to the first unequal correlation. Contrast an exponentially relaxing source with a stationary mixture whose hidden class never changes.

Builds on M14, M17, M22, M24, M26 and M29 · [Reversal examples](../science/sources.md#what-survives-thinning) · [Poisson examples](../science/poisson.md#sharp-threshold) · [Factorial order](../science/moment-order.md) · [Detection cost](../science/loss.md#applying-the-criterion) · VI.B.1 · [One uninterrupted record](../science/uninterrupted.md)

[Counting bridge](COUNTING_BRIDGE.md) · [Back to the project](../README.md)
