"""Finite checks of the path estimate using NumPy only."""

import numpy as np
from numpy.linalg import eigvalsh, norm
from numpy.testing import assert_allclose


def exponential(matrix):
    """Taylor series at norm <= 1/2, then repeated squaring."""
    power = max(0, int(np.ceil(np.log2(2 * norm(matrix, np.inf)))))
    scaled = matrix / 2**power
    out = np.eye(len(matrix), dtype=complex)
    term = out.copy()
    for order in range(1, 21):
        term = term @ scaled / order
        out += term
    for _ in range(power):
        out = out @ out
    return out


def check(n, eps):
    gamma = np.sqrt(eps) / n
    a = np.sqrt(2 * eps / ((n - 1) * (1 - eps)))
    u = np.full(n + 1, a)
    u[[0, -1]] = 1
    d = u / norm(u)
    eye = np.eye(n + 1)
    q = eye - np.outer(d, d)
    b = -np.diff(np.diag(a / u), axis=0)
    r = np.eye(n)[np.arange(n) ^ 1]
    signs = np.diag((-1.0) ** np.arange(n))
    h = b.T @ signs @ b
    k = b.T @ b
    gen = -1j * h - gamma * k / 2
    j = eye.copy()
    for i in range(1, n, 2):
        j[i, i - 1:i + 2] = [a / u[i - 1], -1, a / u[i + 1]]
    inv = np.linalg.pinv(b).T
    ell = 1j * gamma * inv.T @ r @ signs @ inv
    metric = eye - ell / 3
    decay = -(gen.conj().T @ metric + metric @ gen) / gamma
    tol = 1e-9
    assert_allclose(b @ d, 0, atol=tol)
    assert_allclose(b @ j, r @ b, atol=tol)
    assert_allclose(ell, ell.conj().T, atol=tol)
    assert_allclose(1j * (h @ ell - ell @ h), gamma * (j.T @ q + q @ j), atol=tol)
    assert gamma * norm(inv, 2) <= 0.5 + tol
    assert norm(ell, 2) <= 1 / np.sqrt(2) + tol
    assert norm(b @ ell, 2) <= 0.5 + tol
    assert eigvalsh(q @ decay @ q - 0.35 * q)[0] >= -tol
    if n == 6 and eps == 1 / 11:
        signed = exponential(8 * gen / gamma)
        control = exponential(8 * (-1j - gamma / 2) * k / gamma)
        s = norm(signed @ q, 2)**2
        p = norm(control @ q, 2)**2
        assert_allclose([norm(signed, 2), norm(control, 2)], 1, atol=tol, rtol=0)
        assert_allclose(p, np.exp(-8 * eigvalsh(b @ b.T)[0]), atol=tol, rtol=0)
        assert_allclose([s, p], [0.000233268789130557, 0.900937069261], atol=1e-11, rtol=0)
        print(f"Six spins, squared survival: signed {s:.12f}, positive {p:.12f}")


if __name__ == "__main__":
    for size in (2, 4, 6, 12, 32, 64):
        for error in (1 / 8, 1 / 11, 1e-4):
            check(size, error)
    print("Signed path checks passed.")
