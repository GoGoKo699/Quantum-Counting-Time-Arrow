# Reproduce the count-window checks

Run these commands from the repository root with Python 3.10 or newer.

```sh
python -m pip install -r verification/requirements.txt
python verification/run_all.py
```

The script prints 17 rows. It checks the [reversal sources](../science/sources.md) for k from 1 through 5, the [Poisson examples](../science/poisson.md) for B from 1 through 5 and the [moment-order chains](../science/moment-order.md) for D from 3 through 9. The column `n` gives k, B or the active chain dimension D, respectively. A failed check raises an exception.

Before printing the table, the script compares clockwise and counterclockwise four-state cycles with integer arithmetic. Distinct exits reveal reversal in two windows. A triple and a singleton give the same record in both directions, as do four equal exits. Powers zero through seven on the direct sum and eight interpolation fields per block test all widths. Field values outside the probability-generating interval are used only for polynomial arithmetic. These examples check the [comparison proof](../science/comparing-counters.md) against a false one-window rule.

## One uninterrupted record

The script also runs four silent checks with rational arithmetic for the [duration theorem](../science/uninterrupted.md).

1. For a directed three-state cycle with unequal transition rates, use rate-eight Poisson attempts to realize the observed and silent operations. For each of the 64 six-attempt mark sequences, the probability equals that of its reflection under the stationary reverse. At least one probability changes if the sequence is left in its original order.
2. Evaluate the two predictors' gain identity at positive background and with one zero predicted rate. The latter case uses the stationary state as the arbitrary reset and has a nonzero rate correction.
3. Verify the third-order slope of 2/3 in the [nonmixing example](../science/uninterrupted.md#why-relaxation-matters) before the two directions are mixed.
4. For the qutrit chain, insert $`\eta J+\gamma I`$ directly into the density. At zero gaps all single-gap derivatives of the forward-minus-reverse difference vanish through order fourteen. At order fifteen the seventh and eighth gap derivatives equal $`\delta(\eta\delta/2)^{15}`$ and its negative. The script checks zero, equal-to-efficiency and dominant background rates.

These tests check finite matrices and normalizations. Uniform control of arbitrarily long histories is established by the [predictor proof](../science/uninterrupted.md#uniform-bounds-in-time).

## What the rows mean

| Output | Interpretation |
| --- | --- |
| `bins` | First number of adjacent windows that can distinguish the observed record from its reversal. For the Poisson examples the same count must distinguish the record from independent Poisson counts. |
| `degree` | First nonzero order in the detection efficiency. |
| `reverse ranks` | Dimensions of the reachable spaces for the doubled comparison with reversal, starting with zero windows. |
| `min entry` | Smallest entry across both classical mark matrices. |
| `min Choi eigenvalue` | Smallest eigenvalue across both unnormalized quantum Choi matrices. |
| `PGF gap` | Forward minus reversed probability generating function for the quantum example at unit efficiency. |

For example, the second reversal source requires four windows and has ranks 1, 4, 7, 10, 12. Its first nonzero efficiency coefficient has degree five. At unit efficiency the chosen settings give a gap of about 3.15 × 10⁻²⁴. The test counts how many windows reveal a difference. The separate [loss analysis](../science/loss.md) addresses how difficult that difference is to measure.

## Exact tests

The script constructs all three families from their directed edges. Each comparison puts the source beside either its transpose or a scalar Poisson reference. The initial column has a one at each stationary coordinate. The output subtracts the second stationary coordinate from the first.

**All widths and fields at the tested dimensions.** Removing a scalar identity term and rescaling the duration leaves the span of powers unchanged. The remaining matrix is affine in one field. For each field the code grows an invariant space by repeatedly applying that matrix. In an ambient space of size N, Cayley–Hamilton reduces this calculation to powers below N. Each such power is polynomial in the field of degree below N, so N distinct field values span every coefficient by interpolation. The code combines all these spaces after each window. Fraction-free elimination uses Python integers.

**Thinning.** A second calculation groups matrix products by the exact number of insertions of V. It allows arbitrarily many factors of the unmarked map before, between and after insertions. A term at efficiency degree j uses at most j insertions. The script checks vanishing below the predicted degree, then exhibits a nonzero coefficient directly in a mixed time derivative of the physical generating function. In the first two families each window is differentiated twice at zero width. Comparing an even-B Poisson example with its reversal requires one additional derivative in the first window.

**Two windows and high factorial order.** For the chains, the code checks that two windows suffice and that the first distinguishing factorial order is 2D − 3. It differentiates each width D − 1 times at zero. Independently, it inserts the physical count map 2D − 3 times and differentiates the intervening evolution in either of the two central gaps, holding all gaps at zero. After clearing the denominators, the two forward-minus-reverse derivatives must equal +1 and −1, respectively. For D = 9, two windows suffice although all factorial densities through order 14 agree.

## Numerical checks

For each graph the classical memory uses one state per mode. The quantum memory uses the smallest Hilbert dimension whose square fits all modes. Extra modes have zero perturbation. For each realization the perturbation strength is 0.05 divided by the ambient linear dimension.

The code changes from the mode basis to ordinary probability coordinates or a Hermitian matrix basis. It checks positivity of each mark, then checks trace preservation, unitality, adjoint symmetry and the relaxation gap of the sum. It also checks the stationary count rate of one half.

For the finite-width check, the script applies matrix exponential series directly with 120 decimal digits through order 110. The generating arguments alternate between zero and one half. Widths are one, except that the first width is two for the Poisson examples. The comparison runs at efficiencies one half and one. These numerical checks complement the exact span calculations. The [proofs](../science/window-bound.md) cover arbitrary dimensions.
