"""Independent finite checks of stationary jump-count visibility.

States are columns. The rank and derivative tests use exact integer arithmetic.
Physicality uses NumPy and finite-duration generating functions use Decimal.
"""
from decimal import Decimal, localcontext
from math import gcd, isqrt
import numpy as np


def check(ok, message):
    if not ok:
        raise AssertionError(message)


def modes(kind, n):
    """Return S,V. n is k for reversal, B for Poisson, D for the chain."""
    if kind == "chain":
        S = np.zeros((n, n), dtype=int)
        V = np.zeros_like(S)
        for i in range(n - 2):
            V[i, i + 1] = V[i + 1, i] = 1
        S[-1, -2] = S[-2, -1] = V[-2, -1] = 1
        return S, V
    reversal = kind == "reversal"
    diamonds = n - 1 if reversal else n
    size = 3 * n if reversal else 3 * n + 2
    S = np.zeros((size, size), dtype=int)
    V = np.zeros_like(S)
    V[1, 0] = 1
    for j in range(diamonds):
        h = 1 + 3 * j
        a, b, f = h + 1, h + 2, h + 3
        V[a, h], V[f, b] = 1, -1
        S[f, a] = S[a, f] = S[b, h] = S[h, b] = 1
        if reversal:
            V[h, a], V[b, f] = 1, -1
    if reversal:
        V[0, 1] = 1
        S[-2, -1] = S[-1, -2] = V[-2, -1] = 1
    else:
        S[1, 1] = V[0, -1] = 1
    return S, V


def helmert(d):
    """Orthonormal columns, beginning with the normalized uniform vector."""
    Q = np.zeros((d, d))
    Q[:, 0] = 1 / np.sqrt(d)
    for j in range(1, d):
        Q[:j, j], Q[j, j] = 1, -j
        Q[:, j] /= np.sqrt(j * (j + 1))
    return Q


def hermitian_basis(d):
    """Columns are row-major vectorizations of normalized Hermitian matrices."""
    basis = [np.diag(x) for x in helmert(d).T]
    for j in range(d):
        for i in range(j):
            E = np.zeros((d, d))
            E[i, j] = 1
            basis.extend([(E + E.T) / np.sqrt(2), 1j * (E - E.T) / np.sqrt(2)])
    return np.column_stack([x.ravel() for x in basis])


def physical(S, V, quantum):
    """Check both marks individually and the map ignoring the mark."""
    d = isqrt(len(S) - 1) + 1 if quantum else len(S)
    Q = hermitian_basis(d) if quantum else helmert(d)
    D = len(Q)
    delta = 1 / (20 * D)
    P = np.zeros((D, D))
    P[0, 0] = 1
    check(np.linalg.norm(Q.conj().T @ Q - np.eye(D)) < 1e-12, "basis")
    maps = []
    margins = []
    for sign in [1, -1]:
        J = P.copy()
        J[:len(S), :len(S)] += delta * (S + sign * V)
        M = Q @ (J / 2) @ Q.conj().T
        maps.append(M)
        if quantum:
            # M[out, out', in, in'] gives Choi[in, out, in', out'].
            C = M.reshape((d,) * 4).transpose(2, 0, 3, 1).reshape(D, D)
            check(np.linalg.norm(C - C.conj().T) < 1e-12, "Choi Hermiticity")
            margins.append(np.linalg.eigvalsh(C)[0])
        else:
            margins.append(M.min())
    check(min(margins) > 1e-12, "nonpositive map element or Choi eigenvalue")
    total = maps[0] + maps[1]
    unit = np.eye(d).ravel() if quantum else np.ones(d)
    check(np.linalg.norm(total @ unit - unit) < 1e-12, "unitality")
    check(np.linalg.norm(unit @ total - unit) < 1e-12, "trace preservation")
    check(abs(unit @ maps[0] @ unit / d - 0.5) < 1e-12, "stationary count rate")
    check(np.linalg.norm(total - total.conj().T) < 1e-12, "adjoint symmetry")
    check(np.linalg.eigvalsh(total)[-2] <= 0.5, "relaxation gap")
    return min(margins)


def add(basis, v):
    """Fraction-free elimination with primitive integer pivot vectors."""
    for i in range(len(v)):
        x = v[i]
        if not x:
            continue
        if i not in basis:
            g = gcd(*v)
            basis[i] = tuple(a // g for a in v)
            return True
        w = basis[i]
        v = tuple(w[i] * a - x * b for a, b in zip(v, w))
    return False


def operator(M):
    """Keep all arithmetic after this conversion in Python integers."""
    rows = [[(j, x) for j, x in enumerate(row) if x] for row in M.tolist()]
    return lambda v: tuple(sum(x * v[j] for j, x in row) for row in rows)


def closure(basis, apply):
    """Smallest invariant space containing a copy of the input basis."""
    out = dict(basis)
    todo = list(out.values())
    while todo:
        v = apply(todo.pop())
        if add(out, v):
            todo.append(v)
    return out


def derivative(A, V, scale, start, r, orders):
    """Thinning polynomial of a mixed time derivative with denominators cleared."""
    # The scaled generator in bin i is 4*scale*(L + eta*(u_i-1)*J_+).
    drift = operator(4 * (A - scale * np.eye(len(A), dtype=int)))
    counted = operator(A + V)
    polynomial = [start]
    zero = (0,) * len(A)
    for i, order in enumerate(orders):
        weight = -2 if i % 2 == 0 else -1  # 2*(u_i-1), u_i alternating 0 and 1/2
        for _ in range(order):
            polynomial = [
                tuple(a + weight * b for a, b in zip(drift(v), counted(w)))
                for v, w in zip(polynomial + [zero], [zero] + polynomial)
            ]
    return [v[0] - v[r] for v in polynomial]


def finite_signal(A, V, scale, start, r, widths, denominator):
    """Propagate the tilted matrices at efficiency 1/denominator."""
    with localcontext() as context:
        context.prec = 120
        state = tuple(map(Decimal, start))
        for i, width in enumerate(widths):
            # u alternates between 0 and 1/2. Pull exp(-width) out of the sum.
            weight = -2 if i % 2 == 0 else -1
            T = operator(4 * denominator * A + weight * (A + V))
            step = Decimal(width) / (4 * denominator * scale)
            term = state
            for j in range(1, 111):
                term = tuple(x * step / j for x in T(term))
                state = tuple(x + y for x, y in zip(state, term))
        return (state[0] - state[r]) * Decimal(-sum(widths)).exp()


def compare(S, raw_V, scale, widths, reverse, extra, chain=False):
    """Compare the marked process with its reversal or with pure Poisson."""
    r, expected = len(S), len(widths)
    drift = S.copy()
    drift[0, 0] = scale
    ref_A = drift.T if reverse else np.array([[scale]])
    ref_V = raw_V.T if reverse else np.array([[0]])
    size = r + len(ref_A)

    def pair(X, Y):
        Z = np.zeros((size, size), dtype=int)
        Z[:r, :r], Z[r:, r:] = X, Y
        return Z

    A, V = pair(drift, ref_A), pair(raw_V, ref_V)
    v0 = tuple(int(i in (0, r)) for i in range(size))
    start = {0: v0}

    def visible(space):
        return any(v[0] != v[r] for v in space.values())

    # Use one interpolation node per dimension. Cayley-Hamilton reduces
    # every fixed-field Krylov space to powers through degree size - 1.
    pencil = [operator(size * A - j * V) for j in range(size)]
    W = start
    ranks = [1]
    for i in range(1, expected + 1):
        new = dict(W)
        for T in pencil:
            for v in closure(W, T).values():
                add(new, v)
        W = new
        ranks.append(len(W))
        check(visible(W) == (i == expected), (r, reverse, "bins", i, ranks))

    # Independent word test: exact number of V insertions with arbitrarily
    # many A factors between them, including before and after the word.
    step, insert = operator(A), operator(V)
    W = closure(start, step)
    q = 2 * r - 3 if chain else expected + 1
    for degree in range(q + 1):
        check(visible(W) == (degree == q), (r, reverse, "degree", degree))
        if degree < q:
            new = {}
            for v in W.values():
                add(new, insert(v))
            W = closure(new, step)
    if chain:
        # Differentiate the factorial density in just one central gap.
        # The drift is scaled by scale, each J_+ by 2*scale.
        J = operator(A + V)
        L = operator(A - scale * np.eye(size, dtype=int))
        for split, sign in [(r - 2, 1), (r - 1, -1)]:
            v = v0
            for i in range(q):
                if i == split:
                    v = L(v)
                v = J(v)
            check(v[0] - v[r] == sign, (r, split, "gap derivative"))
    orders = [r - 1, r - 1] if chain else [2] * expected
    orders[0] += extra
    coeff = derivative(A, V, scale, v0, r, orders)
    check(not any(coeff[:q]) and coeff[q] != 0, (r, reverse, "derivative", coeff))
    for denominator in [2, 1]:
        value = finite_signal(A, V, scale, v0, r, widths, denominator)
        check(abs(value) > Decimal("1e-90"), (r, reverse, denominator, value))
    return ranks, value


def verify(kind, n):
    S, V = modes(kind, n)
    r = len(S)
    d = isqrt(r - 1) + 1
    chain = kind == "chain"
    expected = {"chain": 2, "reversal": 2 * n, "poisson": n + 1}[kind]
    degree = 2 * n - 3 if chain else expected + 1
    widths = [1] * expected
    if kind == "poisson":
        widths[0] = 2
    extra = int(kind == "poisson" and n % 2 == 0)
    # Inactive padding is unreachable. Check both physical choices of scale.
    for D in sorted({r, d * d}):
        ranks, value = compare(S, V, 20 * D, widths, True, extra, chain)
        if kind == "poisson":
            compare(S, V, 20 * D, widths, False, 0)
    classical = physical(S, V, False)
    quantum = physical(S, V, True)
    print(f"{kind:8} n={n}  bins={expected}  degree={degree}  "
          f"reverse ranks={ranks}  min entry={classical:.3g}  "
          f"min Choi eigenvalue={quantum:.3g}  PGF gap={value:.4E}")


def compare_cycles():
    """Check all two-window Taylor coefficients for small directed cycles.

    Transposing the stationary process reverses the direction. At integer
    fields 0,...,7 the powers span every field by polynomial interpolation.
    Cayley-Hamilton on each direct sum bounds the required powers by seven.
    """
    for exits, expect in [([1, 2, 3, 4], True), ([2, 1, 1, 1], False),
                          ([1, 1, 1, 1], False)]:
        r = np.diag(exits).astype(object)
        p = np.array([12 // x for x in exits], dtype=object)
        jumps = [np.roll(r, step, axis=0) for step in (1, -1)]
        check(all(not ((j - r) @ p).any() for j in jumps), "nonstationary")
        one = set()
        two = False
        actions = []
        for u in range(8):
            powers = [np.eye(4, dtype=object) for j in jumps]
            for _ in range(8):
                actions.append(powers)
                powers = [(u*j - r) @ a for j, a in zip(jumps, powers)]
        for a, b in actions:
            v, w = a @ p, b @ p
            check(sum(v) == sum(w), "one window distinguishes reversal")
            one.add((tuple(v), tuple(w)))
        for c, d in actions:
            left, right = c.sum(axis=0), d.sum(axis=0)
            if any(left @ v != right @ w for v, w in one):
                two = True
                break
        check(two == expect, ("two-window comparison", exits))


def uninterrupted_checks():
    """Rational tests of reversal, predictor gains and the long-chain signal."""
    from fractions import Fraction as Q
    from itertools import product

    # Uniformization at rate eight, with nonuniform stationary probabilities.
    # A bit marks whether a potential jump gave an observed click.
    rates = np.diag([1, 2, 3]).astype(object)
    L = np.roll(rates, 1, axis=0) - rates
    J = np.diag([0, 1, 2]).astype(object)
    pi = np.array([Q(6, 11), Q(3, 11), Q(2, 11)], dtype=object)
    check(not (L @ pi).any(), "stationary column")
    I = np.eye(3, dtype=object)
    B = Q(1, 3)*J + Q(1, 6)*I
    forward = [I + Q(1, 8)*(L-B), Q(1, 8)*B]
    reverse = [np.diag(pi) @ a.T @ np.diag(1/pi) for a in forward]
    check(all((a >= 0).all() for a in forward + reverse), "step positivity")
    check((sum(reverse).sum(axis=0) == 1).all(), "reverse normalization")

    def probability(steps, word):
        v = pi
        for bit in word:
            v = steps[bit] @ v
        return sum(v)

    unequal = False
    for word in product((0, 1), repeat=6):
        p = probability(forward, word)
        check(p == probability(reverse, word[::-1]), "stationary reverse")
        unequal |= (p != probability(reverse, word))
    check(unequal, "all observed words accidentally symmetric")

    # A predictor can assign zero rate to the next click. Complete such
    # a reset with the stationary column, never divide by zero.
    row = np.array([0, 1, 2], dtype=object)
    for eta, dark in ((Q(1, 7), Q(0)), (Q(1, 10), Q(1, 3))):
        def predictor(v):
            signal = J @ v
            lam = dark + eta*sum(signal)
            after = (dark*v + eta*signal)/lam if lam else pi
            gain = row @ (after-v)
            cov = row @ signal - sum(signal)*(row @ v)
            check(lam*gain == eta*cov, "gain normalization")
            return lam, gain, cov
        lv, gv, cv = predictor(pi)
        lw, gw, cw = predictor(I[:, 0])
        check(lv*(gv-gw) == eta*(cv-cw)+(lw-lv)*gw, "gain mismatch")
        check((lw-lv)*gw != 0 or dark > 0, "zero-rate control is inactive")

    # Unit-speed cycle with self-click rates (0,1,2).
    cycle = np.roll(I, 1, axis=0) - I
    init = np.array([Q(1, 3)]*3)
    slope = sum(J @ J @ cycle @ J @ init - J @ cycle @ J @ J @ init)
    check(slope == Q(2, 3), "third-order gap slope")

    # Direct qutrit matrices in the nine orthonormal modes. Include the
    # background in every insertion and allow all events between them.
    S, V = modes("chain", 9)
    P = np.zeros((9, 9), dtype=object)
    P[0, 0] = 1
    eye = np.eye(9, dtype=object)
    delta = Q(1, 180)
    drift = P + delta*S.astype(object) - eye
    click = (P + delta*(S+V).astype(object))*Q(1, 2)
    for eta, dark in ((Q(1, 3), Q(0)), (Q(1, 7), Q(1, 7)),
                      (Q(1, 100), Q(2, 3))):
        observed = eta*click + dark*eye
        powers = [eye]
        for _ in range(15):
            powers.append(powers[-1] @ observed)
        for degree in range(3, 16):
            for split in range(1, degree):
                a, b = powers[split], powers[degree-split]
                gap = (b @ drift @ a - a @ drift @ b)[0, 0]
                sign = (split == 7) - (split == 8) if degree == 15 else 0
                expected = sign*delta*(eta*delta/2)**15
                check(gap == expected, ("observed gap", degree, split))


if __name__ == "__main__":
    uninterrupted_checks()
    compare_cycles()
    for family in ("reversal", "poisson"):
        for index in range(1, 6):
            verify(family, index)
    for dimension in range(3, 10):
        verify("chain", dimension)
