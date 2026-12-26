"""Deterministic finite checks of clock conversion. Run with Python 3."""

from functools import reduce
from itertools import product
from math import comb

import numpy as np
from scipy.sparse import csr_matrix
from scipy.special import ndtr
from scipy.stats import binom


H = np.array([0, 1, 3])
ETA = np.array([0.5, 0.2, 0.8])
Q = 1 - ETA
THETA = 0.713
ATOL = 5e-11
errors = {}


def check(name, actual, expected):
    np.testing.assert_allclose(actual, expected, atol=ATOL, rtol=0,
                               equal_nan=False, err_msg=name)
    errors[name] = max(errors.get(name, 0), np.max(np.abs(actual - expected)))


def rate(h, eta):
    """Compare pair optimization, interval intersection and type curvature."""
    a = np.sqrt((1 - eta) / eta)
    radii = (h[:, None] - h) / (a[:, None] + a)
    upper, lower = np.unravel_index(radii.argmax(), radii.shape)
    radius = radii[upper, lower]
    c = max(h - radius * a)
    check("interval contact", c, min(h + radius * a))
    check("minimax radius", max(((h - c) / a) ** 2), radius**2)
    p = a[upper] / (a[upper] + a[lower])
    curvature = a[upper]**2 / p + a[lower]**2 / (1 - p)
    check("charge variance", (h[upper] - h[lower])**2 / curvature, radius**2)
    return 4 * radius**2, c, p


def local_kraus(theta):
    """The first operator transmits. The other three emit vacuum."""
    ops = np.zeros((4, 4, 3), complex)
    ops[0, :3] = np.diag(np.sqrt(ETA) * np.exp(1j * theta * H))
    ops[1:, 3] = np.diag(np.sqrt(Q))
    return ops


def choi(name, stack):
    out, inp = stack.shape[-2:]
    v = stack.reshape(-1, inp)
    check(name + " trace preservation", v.conj().T @ v, np.eye(inp))
    k = stack.reshape(-1, out * inp)
    return k.T @ k.conj()


def rounded_normal(delta, sd):
    """Mass in a unit cell. Reflect to avoid subtracting two CDFs near one."""
    return ndtr((0.5 - abs(delta)) / sd) - ndtr((-0.5 - abs(delta)) / sd)


def programming():
    n, m, c, variance = 2, 32, 2, 4
    words = np.array(list(product(range(3), repeat=n)))
    charges = H[words].sum(axis=1)
    records = list(product(range(4), repeat=n))
    x = np.arange(m + 1)
    r = np.arange(-max(charges), m - min(charges) + 1)
    # A final orthogonal coordinate collects the ideal tails beyond this range.
    ne, nr, ny, nb = len(records), len(r) + 1, 4**n, len(words)
    ideal = np.zeros((ne, nr, ny, nb))
    joint = np.zeros((ne, nb, len(x)))
    outside = np.zeros(nb)
    rows, cols, amplitudes = [], [], []
    vi = (H - c)**2 * ETA / Q
    for e, record in enumerate(records):
        lost = np.array(record) - 1
        labels = lost[lost >= 0]
        t = n * c + np.sum((H[labels] - c) / Q[labels])
        sd = np.sqrt(n**0.75 + np.sum((variance - vi[labels]) / Q[labels]))
        mu = m / 2 - t
        tails = ndtr((r[0] - 0.5 - mu) / sd) + ndtr((mu - r[-1] - 0.5) / sd)
        mass = np.r_[rounded_normal(r - mu, sd), tails]
        check("rounded mass", mass.sum(), 1)
        for b, word in enumerate(words):
            if np.any((lost >= 0) & (lost != word)):
                continue
            prob = np.prod(np.where(lost >= 0, Q[word], ETA[word]))
            y = np.ravel_multi_index(np.where(lost >= 0, 3, word), (4,) * n)
            ideal[e, :, y, b] = np.sqrt(prob * mass)
            center = charges[b] + mu
            joint[e, b] = prob * rounded_normal(x - center, sd)
            outside[b] += prob * (ndtr((-0.5 - center) / sd)
                                  + ndtr((center - m - 0.5) / sd))
            rows.extend((e * nr + x - charges[b] - r[0]) * ny + y)
            cols.extend(b * len(x) + x)
            amplitudes.extend(np.sqrt(joint[e, b]))

    marginal = joint.sum(axis=0)
    check("program mass", marginal.sum(axis=1) + outside, np.ones(nb))
    values = np.asarray(amplitudes) / np.sqrt(marginal.ravel()[cols])
    w = csr_matrix((values, (rows, cols)), shape=(ne * nr * ny, nb * len(x)))
    check("full isometry", (w.T @ w).toarray(), np.eye(w.shape[1]))
    clock = np.sqrt(binom.pmf(x, m, 0.5))
    d2 = ((np.sqrt(marginal) - clock)**2).sum(axis=1) + outside
    for theta in (0.0, THETA, 2 * np.pi - 0.29):
        direct = np.array([reduce(np.kron, ops)
                           for ops in product(local_kraus(theta), repeat=n)])
        frequency = np.r_[r, 0][:, None, None] + charges
        exact = ideal * np.exp(1j * theta * frequency)
        check("physical vs ideal Choi", choi("physical", direct), choi("ideal", exact))
        program = clock * np.exp(1j * theta * x)
        actual = (w @ np.kron(np.eye(nb), program[:, None])).reshape(ideal.shape)
        choi("programmed", actual)
        diff = (actual - exact).reshape(-1, nb)
        check("error Gram matrix", diff.conj().T @ diff, np.diag(d2))
        check("operator norm", np.linalg.norm(diff, 2), np.sqrt(max(d2)))
    print(f"Full processor dimensions {w.shape}, dilation error {np.sqrt(max(d2)):.8f}")


def posterior(n, k, upper, lower):
    likelihood = binom.pmf(upper, k, Q[2]) * binom.pmf(lower, n - k, Q[0])
    return likelihood / likelihood.sum()


def type_basis(n, dim):
    """One column per tag, with equal amplitudes on words of that type."""
    basis = np.zeros((dim**n, n + 1))
    for word in product((0, 2), repeat=n):
        k = word.count(2)
        basis[np.ravel_multi_index(word, (dim,) * n), k] = 1 / np.sqrt(comb(n, k))
    return basis


def physical_branch():
    # Erase the first two of four probes, with one loss of each type.
    ops = local_kraus(THETA)
    # The finite prior band at n=4 contains tags 0 through 3.
    prepared = type_basis(4, 3) / 2
    prepared[:, 4] = 0
    decoded = np.kron(np.eye(16)[:, -1:], type_basis(2, 4))
    density = np.zeros((5, 5), complex)
    for first, second in ((1, 3), (3, 1)):
        kraus = reduce(np.kron, (ops[first], ops[second], ops[0], ops[0]))
        branch = decoded.T @ kraus @ prepared
        # The surviving upper count is one below the tag in this branch.
        v = np.pad(np.diag(branch, k=1), 1)
        density += np.outer(v, v.conj())
    k = np.arange(4)
    # Six choices of the erased pair have the same probability.
    prob = np.mean(binom.pmf(1, k, Q[2]) * binom.pmf(1, 4 - k, Q[0]))
    check("branch probability", comb(4, 2) * density.trace(), prob)
    target = np.r_[np.sqrt(posterior(4, k, 1, 1)) * np.exp(3j * THETA * k), 0]
    check("conditional state", density / density.trace(), np.outer(target, target.conj()))


def pilot(repeats):
    """Exact joint law of two sums of outcomes in {-1, 0, 1}."""
    amplitudes = local_kraus(THETA) @ (np.array([1, 1, 0]) / np.sqrt(2))
    a, b = amplitudes[0, :2]
    loss = np.sum(abs(amplitudes[:, 3])**2)
    laws = []
    for axis in (1, 1j):
        step = [abs(a - axis.conjugate() * b)**2 / 2, loss,
                abs(a + axis.conjugate() * b)**2 / 2]
        law = np.ones(1)
        for _ in range(repeats):
            law = np.convolve(law, step)
        laws.append(law)
    s = np.arange(-repeats, repeats + 1)
    mean = s @ laws[0] + 1j * (s @ laws[1])
    check("pilot mean", mean / repeats, np.sqrt(ETA[0] * ETA[1]) * np.exp(1j * THETA))
    z = np.exp(1j * np.angle(s[:, None] + 1j * s))
    probability = np.outer(*laws)
    check("pilot mass", probability.sum(), 1)
    return z, probability


def extraction(n):
    repeats = int(np.ceil(np.sqrt(n)))
    m = 16 * (n + 2 * repeats)
    k = np.arange(n + 1)
    k = k[abs(k - n / 3) <= n**(2 / 3)]
    p = posterior(n, k, n // 15, n // 3)
    mode = k[p.argmax()]
    check("central mode", mode, n // 3)
    charge = 3 * (k - mode)
    state = np.sqrt(p) * np.exp(1j * THETA * charge)
    aliased = np.sqrt(p) * np.exp(1j * (THETA + 2 * np.pi / 3) * charge)
    check("alias invariance", state, aliased)
    r = np.arange(3)
    residue = np.exp(1j * THETA * r) / np.sqrt(3)
    check("residue separation", np.vdot(residue, residue * np.exp(2j * np.pi * r / 3)), 0)
    x = m // 2 + charge[:, None] + r
    target = np.sqrt(binom.pmf(x, m, 0.5)) * np.exp(1j * THETA * (x - m // 2))
    overlap = target.conj().T @ state
    coarse = abs(overlap[0])**2
    exact = abs(overlap @ residue)**2
    check("residue alignment", exact, np.sum(abs(overlap))**2 / 3)
    z, law = pilot(repeats)
    measured = np.sum(law * abs(np.polynomial.polynomial.polyval(z, overlap))**2 / 3)
    if not (0.32 < coarse <= 1 / 3 + ATOL and coarse < measured <= exact + ATOL
            and 0.97 < exact <= 1 + ATOL):
        raise AssertionError((n, coarse, measured, exact))
    print(f"{n:5d} {2 * repeats:7d} {m:7d} {coarse:12.8f} {measured:12.8f} {exact:12.8f}")
    return coarse, measured, exact


def main():
    check("qutrit rate and optimizer", np.array(rate(H, ETA)), np.array([16, 2, 1 / 3]))
    for eta in (0.2, 0.5, 0.83):
        value, _, _ = rate(np.arange(2), np.full(2, eta))
        check("qubit rate", value, eta / (1 - eta))
    programming()
    physical_branch()
    print(" bulk  pilots  clocks   one sector       finite        exact")
    results = np.array([extraction(n) for n in (60, 240, 960, 3840)])
    if not np.all(np.diff(results, axis=0) > 0):
        raise AssertionError("Expected increasing fidelities on the four chosen branches")
    print(f"PASS   {len(errors)} identity checks   max residual {max(errors.values()):.3g}")


if __name__ == "__main__":
    main()
