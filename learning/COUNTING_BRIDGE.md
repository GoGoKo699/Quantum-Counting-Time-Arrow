# From individual clicks to a direction of time

[Project overview](../README.md) · [Thirty milestones](MILESTONES.md) · [Model and assumptions](../science/model.md)

A detector saves two totals, one from each half of a run. The first half has no clicks. The second has two. Does that tell us which way the recording was played?

One run is ambiguous. The useful question is whether repeated runs make that ordered pattern more likely than its reflection. Sometimes even the complete two-window distribution is identical in both directions, whatever widths we choose. The source can still leave evidence in a longer list.

## From energy exchange to an unmarked click

For the [four-state comparison](../science/comparing-counters.md), use the [published review, PRX Quantum 5, 020201 (2024)](https://www.pas.rochester.edu/~gtlandi/download/prxquantum.5.020201.pdf#page=24). In equations (115)–(116), replace the phase weight by u on every transition that changes the energy. Leave it at one on elastic events. The thermal pairing discussed around equation (338) constrains rates even though the observer loses the direction and energy of each jump.

Compare two different questions. Setting u to zero asks for an empty interval. Giving a downward and upward jump opposite energy weights would instead measure a signed current. Here a state with exit rate a survives an empty interval of length t with probability exp(−at). Equal rates hide the individual state, while two consecutive transitions within a pair reveal the product of its rates.

## One review to start from

Gabriel T. Landi, Michael J. Kewming, Mark T. Mitchison and Patrick P. Potts, [*Current fluctuations in open quantum systems: Bridging the gap between quantum continuous measurements and full counting statistics*](https://arxiv.org/pdf/2303.04270), arXiv 2303.04270v5.

The review connects the state of a source, the clicks a detector sees and the statistics of integrated currents. These sections are enough to enter the project.

- **II.A and II.C** give the unconditional evolution and the effect of a jump. Follow one possible click from the system to the detector.
- **II.D.1** explains imperfect detection. Keep track of what happens to the system after a missed click.
- **III.A and III.D.1** connect current correlations with pairs of jump times. They help explain why a two-point measurement can miss an asymmetry.
- **IV.A, especially equations (114)–(116)** weights jumps by a counting field. This is the starting equation for the project. Section IV.A.3 gives the classical counterpart.
- **V.B** turns operator evolution into matrix multiplication. This makes memory dimension visible in the proof.
- **VI.B and VI.B.1** give the probability of a jump history and explain stationarity. Keep the final interval without a jump when forming a likelihood.

The review supplies the counting formalism. The arguments about the minimum number of windows, the first distinguishing factorial moment and the cost of detection under loss are developed in the linked science pages.

## From jumps to one recorded number

**M01–M05** · [Two physical realizations](../science/model.md#two-physical-realizations)

A jump can change the hidden state and send a click to the detector. Several distinct jumps may send exactly the same click. Others change the state silently. The source runs continuously, including during any interval whose total we later ignore.

In the review, each jump channel can carry a weight ν. Give weight one to every channel that makes a click and zero to every silent channel. This produces a single stream of unit counts. Signed currents, multiple resolved labels and continuous diffusive records would give different observation models.

The project's symbols have distinct jobs.

- **L** evolves the state when we average over all outcomes.
- **J** adds the jump contributions that generate a recorded click. The jump rate in a stationary state is λ = ℓJr.
- **r** is the initial stationary column. **ℓ** takes the trace in the quantum description or sums the classical weights.
- **D** counts real linear coordinates. A d-level Hermitian matrix has d real diagonal entries and two real numbers per off-diagonal pair, giving d². A classical source with m persistent states uses m.

The trace coordinate is useful even for a normalized source. A column that carries only histories with certain counts has a trace equal to the probability of those histories. Dropping that weight would lose part of the signal.

## From the review's counting field to a window

**M06–M10** · [Counting equation](../science/model.md#the-counting-equation)

In equation (114), the review collects histories by multiplying each count sector by a Fourier phase. Here we use a real number u between zero and one. Give each click a factor u. A history with N clicks receives u multiplied by itself N times. An empty window always contributes one.

In a short interval of duration dt the contribution from histories with no recorded click is I + (L − J)dt to first order. A click contributes uJdt. Adding the two gives an evolution with generator

**M(u) = L + (u − 1)J.**

This is the unit-count version of equations (115)–(116). At u = 1, every history keeps its full weight. At u = 0, only histories with no click in that window contribute. Averaging over all runs gives the probability of silence.

For successive windows, propagate the weighted column for the first duration, change u and continue from the resulting column. Apply ℓ only at the end. The same averages can be computed directly from stored totals. No change of field requires an intervention in the experiment.

To reverse a one-second window followed by a two-second window, compare with a two-second window followed by a one-second window and reverse the associated weights too. Equal fields on adjacent windows combine into one longer window. An ignored interval inside a run keeps evolving the state at field one.

A scalar stationary two-point correlation is unchanged when the lag changes sign. Shifting the observation times and exchanging the two factors leaves the product unchanged. Two windows can still reveal a direction because a count distribution includes correlations of three or more clicks.

## A two-window calculation

**M19–M22** · [Physical source](../science/sources.md#a-pair-of-physical-operations) · [Shortest distinguishing walk](../science/sources.md#an-explicit-distinguishing-experiment)

Take the three-coordinate example with k = 1. It fits a three-state classical source or a qubit with one spare coordinate. Use two equal windows of width t. On each run calculate two scores from the same counts.

- The forward score is zero if the first window contains a click. Otherwise start at one and halve the score for each click in the second window.
- The reverse score interchanges the two windows.

Counts (0, 2) give scores ¼ and 0. Counts (2, 0) give 0 and ¼. An empty run gives 1 and 1. Runs with clicks in both windows contribute zero to both averages. Keep every run in the denominator.

These scores use fields 0 and ½. In the construction, write a = (1 + u)/2 and x = (u − 1)/(u + 1). The two a values are ½ and ¾. The two x values are −1 and −⅓.

The shortest path enters a junction, visits the endpoint, returns to the junction and exits. Each step contributes a factor δ, the small perturbation in the physical source. The endpoint visit changes under reversal. Including the entrance and exit, the field factor is (−1)(−⅓)(−⅓ + 1) = 2/9.

Each window contains two steps in this leading contribution. The two exponential expansions give a combined factorial divisor of four. Multiplying 2/9 by the squares of ½ and ¾ and dividing by four gives **1/128**. The leading forward minus reverse mean is therefore **δ⁴t⁴ / 128**. Higher powers of t cannot cancel this term for all sufficiently small positive widths.

The four steps belong to an expansion of the dynamics. The detector needs only two totals. A nonzero mean difference proves that the laws differ, even if a practical experiment would require many repetitions.

## From the example to a universal limit

**M11–M18** · [Window proof](../science/window-bound.md) · [Finding an experiment from exact matrices](../science/model.md#finding-a-witness-from-exact-matrices)

The example identifies one useful width coefficient. To cover every stationary source, allow every power of M(u) within a window. Collect the columns accessible after each additional window into a linear space. Once a window adds no direction, no future choice of fields can enlarge that space.

The crucial restriction is that a window holds a single field. Applying another power at the same field stays within that window's span. The [growth lemma](../science/window-bound.md#a-growth-lemma-for-one-counting-variable) shows why hiding a later discrepancy costs at least three new directions per hidden window.

Two comparisons use this observation differently.

- For **independent Poisson counts**, divide out the generating function at the measured mean rate. A later departure after B agreeing windows needs at least 3B + 2 coordinates.
- For **time reversal**, pair the forward matrices with their transposes. Agreement forces the columns reached halfway through a comparison to have zero alternating pairing with each other. The [last dimension argument](../science/window-bound.md#why-the-last-two-spare-dimensions-cannot-help) gives the exact ceiling of 2⌊D/3⌋ windows for any irreversible record.

The floor symbol means round down. The bounds concern some choice of widths given the source. They do not prescribe one schedule that works for every source.

**M20–M24** · [Diamond crossings](../science/sources.md#why-fewer-windows-cannot-work) · [Poisson family](../science/poisson.md#the-first-reversal-signal)

To delay the directional effect, put two competing paths between successive junctions. Within one window their opposite signed coordinates cancel. A boundary can break the cancellation. In the reversal example every such pair must be crossed both out and back. The Poisson example uses a separate directed route that also fixes the entire common law on the shorter partitions. Its first window is longer to keep the two ends distinguishable when their field signs alone would cancel.

## How many distinct clicks carry the signal?

**M25–M26** · [Moment argument](../science/loss.md#why-the-first-possible-moment-has-order-b--2) · [Counting insertions](../science/moment-order.md#counting-insertions-instead-of-windows)

For N clicks there are N(N − 1) ordered ways to select two distinct ones. Taking the average gives the second factorial moment. Products of these counts of choices across windows describe more complicated patterns. Let q be the smallest number of selected clicks for which the forward and reflected factorial measures differ.

Agreement through B windows forces q ≥ B + 2. The proof counts changes of field, including the two outside edges of a recording. The changes sum to zero. This extra constraint rules out even a possible contribution of degree B + 1.

To bound q from above, insert J once per selected click. Evolve under L between insertions, allowing any additional clicks. Counting insertions gives a different sequence of reachable spaces. In the doubled representation, sufficiently long agreement would leave only successive powers of the jump matrix to add directions. Its characteristic polynomial eventually closes that space. This gives the sharp bound **q ≤ 2D − 3** for an irreversible source.

The [chain example](../science/moment-order.md#a-chain-that-attains-the-bound) shows how to meet that bound. Each selected jump can advance by one link. Free evolution cannot advance along the chain. Reaching the directional transition and returning takes D − 2 insertions each way, plus the transition itself. Yet only [two totals](../science/moment-order.md#seeing-the-difference-with-two-totals) are needed. Their joint distribution can encode a high-order correlation inside just two windows.

## From a visible direction to a trial budget

**M27–M30** · [Testing theorem](../science/loss.md#fixed-horizon-testing-theorem) · [Matching tests](../science/loss.md#when-a-prescribed-count-schedule-attains-the-bound)

A true click is retained independently with probability η. A missed click contributes one to the observed field weight, while a detected click contributes u. Their average replaces u by **1 + η(u − 1)**. This is the independent-loss specialization of the imperfect detector in II.D.1.

Each selected click must survive. An order-q difference therefore carries q factors of η. Refining the windows extends the lower-order agreement to the timestamps themselves. For any fixed irreversible source, at least one finite partition captures a difference of order q. The coarsest partition that reveals any difference need not achieve that order.

Consider a qutrit with d = 3 and D = 9. Three sources illustrate how the two limits differ.

- The [source requiring the most windows](../science/sources.md#what-survives-thinning) agrees through five windows. Six appropriately chosen windows reveal a seventh-order signal. Without dark counts the required repetitions scale as η⁻⁷. With a fixed positive dark rate they scale as η⁻¹⁴.
- The [Poisson example](../science/poisson.md#the-first-reversal-signal) agrees with independent Poisson counts through two windows. Three windows of widths 2, 1, 1 reveal a fourth-order signal. The corresponding costs scale as η⁻⁴ and η⁻⁸.
- The [long chain](../science/moment-order.md#seeing-the-difference-with-two-totals) needs just two windows. Selecting eight distinct clicks in the first and seven in the second reveals its fifteenth-order signal. It has the steepest costs, η⁻¹⁵ and η⁻³⁰.

These comparisons fix the source, trial duration and target error strictly between zero and one half. Each trial starts independently in stationarity with the same unknown direction. The dark process is independent and homogeneous Poisson. In fixed time units, if its bounded rate is γ, the trial cost scales as the qth power of **(η + γ) / η²** as efficiency falls toward zero. Constants can depend strongly on the source and the horizon. Neither the window count nor the exponent alone tells us whether a particular detector has enough data.

## From repeated trials to one long run

**M29–M30** · [One uninterrupted record](../science/uninterrupted.md) · [Why relaxation matters](../science/uninterrupted.md#why-relaxation-matters)

Imagine leaving the qutrit counter on all night. Divide the record into pairs of short consecutive windows. If one pair has counts 9 and 7, its contribution to the chain statistic is $`(9)_8(7)_7=9!\,7!`$. With counts 7 and 9 it contributes zero. Multiplying by falling factorials counts all choices of the selected clicks. The example distinguishes a pair of count patterns. A direction emerges from the **mean** over many blocks.

A large count in one block can change our prediction for the next. The unconditional dynamics erase this influence exponentially with the intervening time. Consequently the variance of an average still decreases in inverse proportion to the number of blocks. This step needs a property of the source in addition to stationarity.

Could a predictor using the precise click times do better? Run one model of the source in each direction, updating both from the same observed past. In the language of Section VI.B, divide each unnormalized conditional state by its trace to obtain the normalized predictor. The predicted click rate is the background plus efficiency times the conditional signal rate. A difference in those two predictions is useful evidence.

The [filter argument](../science/uninterrupted.md#why-each-missing-correlation-costs-a-factor) starts with questions about future clicks. Updating a question about one future click introduces a question involving two. Agreement of stationary correlations through order fourteen makes the lower orders cancel. Relaxation limits how long any earlier difference still matters. Together these facts bound the predictive advantage even over an entire night. The fifteenth-order example costs the same powers of efficiency in observation time as it did in independent trials.

[Thirty milestones](MILESTONES.md) · [Return to the project](../README.md)
