"""Deterministic full-space checks of the GHZ gap constructions."""

from math import atanh, ceil, log, sqrt, tanh

import numpy as np

ALPHA = 0.1
C = 8
TOL = 1e-9


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def blocks(sizes):
    """Return X, Z and the number of defective repetition blocks, on all strings."""
    n = sum(sizes)
    bits = np.arange(1 << n)
    x = np.zeros((len(bits), len(bits)))
    z = np.zeros(len(bits))
    defects = np.zeros(len(bits))
    start = 0
    for size in sizes:
        mask = ((1 << size) - 1) << start
        x[bits, bits ^ mask] += 0.5
        z += 0.5 - ((bits >> start) & 1)
        defects += ((bits & mask) != 0) & ((bits & mask) != mask)
        start += size
    return x, np.diag(z), defects


def lock_and_bus(x, z, m):
    ident = np.eye(len(x))
    j = m / 2
    lock = j**2 * ident - z @ z
    bus = (1 + j) * ident + lock - x @ x - x / m
    return lock, bus


def check_odd(x, bus, n):
    """Compare the one-field resolvent term with its scalar integral."""
    for energy in (0, -0.5, -1):
        u2 = 1 - energy
        r = np.linalg.inv(bus + x / n - energy * np.eye(len(x)))
        # I_n = integral on [0,infinity) of exp(-u*t) sin(t/2)^n.
        # Integrate twice by parts to reduce n by two.
        integral = 2 / (1 + 4 * u2)
        for s in range(3, n + 1, 2):
            integral *= s * (s - 1) / (s**2 + 4 * u2)
        prediction = 2 * (1 + 1 / n) * integral / (1 + 4 * u2)
        np.testing.assert_allclose(r[0] @ x @ r[:, -1] / n, prediction,
                                   atol=1e-13, rtol=1e-11)


def qudit_bus(x, lock, bus, n, C=C):
    """Assemble the two-site expansion and check against the square form."""
    d = len(x)
    levels = ceil(log(C**2 * n, 2 * C))
    shift = np.diag(np.ones(levels - 1), -1)
    ident = np.eye(levels)
    direct = np.kron(ident, lock + (1 + n / 2) * np.eye(d) - x / n)
    direct -= C * n * np.kron(shift + shift.T, x)
    direct += (C * n)**2 * np.kron(shift @ shift.T, np.eye(d))
    t = np.kron(ident, x) - C * n * np.kron(shift.T, np.eye(d))
    np.testing.assert_allclose(direct, np.kron(ident, bus) + t.T @ t,
                               atol=1e-12, rtol=0)
    return direct


def couple(lock, bus, m, eps):
    d = len(lock)
    h = np.zeros((d + len(bus),) * 2)
    h[:d, :d] = lock
    h[d:, d:] = bus
    g = sqrt(ALPHA * eps * sqrt(m))
    h[:d, d:2*d] = h[d:2*d, :d] = -g * np.eye(d)
    return h


def two_blocks(n, eps):
    """The equality construction, including nonuniform blocks."""
    bits = np.arange(1 << n)
    split = n // 2
    unequal = (bits ^ (bits >> split)) & 1
    h = np.diag(np.where(unequal, 1 - eps, eps))
    for mask in ((1 << split) - 1, (1 << n) - (1 << split)):
        good = ((bits & mask) == 0) | ((bits & mask) == mask)
        b = bits[good]
        h[b, b ^ mask] = -sqrt(eps * (1 - eps)) / 2
        h[bits[~good], bits[~good]] += eps / 2
    return h


def inspect(h, n, k, eps, name):
    """Use all energy levels and trace out the entire mediator."""
    require(np.array_equal(h, h.T), "symmetry")
    require(np.max(np.triu(h, 1)) == 0, "stoquasticity")
    e, v = np.linalg.eigh(h)
    gap = e[1] - e[0]
    width = e[-1] - e[0]
    require(gap > TOL, "unresolved ground state")
    a = v[:, 0].reshape(-1, 1 << n)
    fid = np.sum((a[:, 0] + a[:, -1])**2) / 2
    require(fid >= 1 - eps - TOL, "GHZ fidelity")
    degree = (n - 1) // k
    if degree > 0:  # The three-site switch at n=3 has k=n.
        limit = tanh(atanh(sqrt(max(0, 1 - fid))) / degree)**2
        require(gap / width <= limit + TOL, "Chebyshev bound")
    if name == "equal":
        np.testing.assert_allclose([e[0], gap, width, fid], [0, eps, 1, 1 - eps],
                                   rtol=0, atol=TOL)
    else:
        require(e[1] < 0 and e[2] >= 0.25 - TOL, "isolated doublet")
        for col, sign in enumerate((1, -1)):
            overlap = (v[0, col] + sign * v[(1 << n) - 1, col])**2 / 2
            require(overlap >= 1 - eps - TOL, "locked cat overlap")
    print(f"{name:7} {n} {k} {eps:.3f} {1-fid:.6g} {gap:.6g} "
          f"{width:.7g} {gap/width:.6g}")
    return e


def check_proof_scale():
    """Check the inverse comparison with the proof's actual qudit scale."""
    c = 256
    for n in range(3, 9):
        x, z, _ = blocks([1] * n)
        d = 1 << n
        lock, bus = lock_and_bus(x, z, n)
        b = qudit_bus(x, lock, bus, n, c)
        for energy in (-1., -.5, 0.):
            m = bus - energy * np.eye(d)
            rb = np.linalg.solve(b - energy * np.eye(len(b)), np.eye(len(b), d))[:d]
            # For m = L L^T, the inverse bounds become bounds on L^T R_B L.
            chol = np.linalg.cholesky(m)
            ev = np.linalg.eigvalsh(chol.T @ rb @ chol)
            require(ev[0] >= 1 / (1 + 4 / c**2) - 1e-10, "lower form bound")
            require(ev[-1] <= 1 + 1e-10, "upper form bound")
            require(rb[0, -1] >= 1 / (1000 * sqrt(n)), "opposite endpoint")
    print("Proof-scale inverse checks passed.")


def main():
    print("model   n k eps   1-F gap width gap/width")
    for n in range(3, 9):
        x, z, _ = blocks([1] * n)
        lock, bus = lock_and_bus(x, z, n)
        if n % 2:
            check_odd(x, bus, n)
        lifted = qudit_bus(x, lock, bus, n)
        for eps in (0.125, 0.002):
            inspect(couple(lock, bus, n, eps), n, 3, eps, "switch")
            inspect(couple(lock, lifted, n, eps), n, 2, eps, "qudit")
            inspect(two_blocks(n, eps), n, (n+1)//2, eps, "equal")

    sizes = [2, 2, 2, 1]
    n, m, eps = sum(sizes), len(sizes), 0.125
    x, z, defects = blocks(sizes)
    physical = couple(*lock_and_bus(x, z, m), m, eps)
    physical += np.diag(np.tile(defects, 2))
    actual = inspect(physical, n, 5, eps, "grouped")
    lx, lz, _ = blocks([1] * m)
    base = np.linalg.eigvalsh(couple(*lock_and_bus(lx, lz, m), m, eps))
    # Each relative-bit pattern yields one copy, shifted by its defect count.
    shifts = [0, 1, 1, 1, 2, 2, 2, 3]
    expected = np.sort(np.concatenate([base + s for s in shifts]))
    np.testing.assert_allclose(actual, expected, rtol=0, atol=TOL)
    check_proof_scale()
    print("All finite checks passed.")


if __name__ == "__main__":
    main()
