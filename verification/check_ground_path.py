"""Finite full-space checks for the prescribed domain-wall ground state."""

from itertools import combinations, product
from math import sqrt

import numpy as np

TOL = 1e-10


def close(actual, expected):
    np.testing.assert_allclose(actual, expected, rtol=0, atol=TOL)


def spin_hamiltonian(n, a):
    """Apply the physical diagonal and spin-flip terms. Site one is the high bit."""
    matrix = np.zeros((1 << n, 1 << n))
    for col in range(1 << n):
        bits = [(col >> (n - j)) & 1 for j in range(1, n + 1)]
        z = [-1] + [1 - 2 * b for b in bits] + [1]
        energy = a * a * (1 - bits[0] + bits[-1])
        for left, right in zip(bits, bits[1:]):
            energy += 2 * left * (1 - right) + 4 * (1 - left) * right
        matrix[col, col] = energy
        for j in range(1, n + 1):
            omega = -a if j in (1, n) else -1
            row = col ^ (1 << (n - j))
            matrix[row, col] = omega * (z[j + 1] - z[j - 1]) / 2
    return matrix


def string_index(n, walls):
    """Read the physical bits from ordered wall positions and a virtual left one."""
    index, bit = 0, 1
    for edge in range(n):
        bit ^= int(edge in walls)
        index = 2 * index + bit
    return index


def exterior_sector(h, count):
    """Shift the sum of one-body actions on ordered exterior basis vectors."""
    n = len(h) - 1
    states = list(combinations(range(n + 1), count))
    location = {walls: j for j, walls in enumerate(states)}
    block = (count - 1) * np.eye(len(states))
    for col, walls in enumerate(states):
        for slot, old in enumerate(walls):
            for new in np.flatnonzero(h[:, old]):
                if new != old and new in walls:
                    continue
                # A nearest-neighbor move to a vacancy preserves the order.
                moved = walls[:slot] + (new,) + walls[slot + 1:]
                block[location[moved], col] += h[new, old]
    indices = [string_index(n, walls) for walls in states]
    signs = [(-1)**sum(walls[1::2]) for walls in states]
    return indices, np.outer(signs, signs) * block


def verify(n, eps):
    beta = 2 * eps / ((n - 1) * (1 - eps))
    a = sqrt(beta)
    full = spin_hamiltonian(n, a)
    close(full, full.T)
    b = np.eye(n, n + 1) - np.eye(n, n + 1, k=1)
    b[0, 0], b[-1, -1] = a, -a
    h = b.T @ b
    levels = np.linalg.eigvalsh(h)
    close(levels[1:], np.linalg.eigvalsh(b @ b.T))

    rebuilt = np.zeros_like(full)
    seen = []
    all_levels = []
    for count in range(1, n + 2, 2):
        indices, block = exterior_sector(h, count)
        seen.extend(indices)
        section = np.ix_(indices, indices)
        rebuilt[section] = block
        predicted = sorted(count - 1 + sum(values)
                           for values in combinations(levels, count))
        close(np.linalg.eigvalsh(full[section]), predicted)
        all_levels.extend(predicted)
    np.testing.assert_array_equal(sorted(seen), np.arange(1 << n))
    # Compare even the inter-sector zeros and the signs of reverse hops.
    close(full, rebuilt)
    energies, vectors = np.linalg.eigh(full)
    close(energies, sorted(all_levels))

    path = [((1 << j) - 1) << (n - j) for j in range(n + 1)]
    z = 2 + (n - 1) * beta
    target = np.zeros(1 << n)
    target[path] = np.array([1.] + [a] * (n - 1) + [1.]) / sqrt(z)
    close(full @ target, 0.)
    close(abs(target @ vectors[:, 0]), 1.)
    close((vectors[0, 0] + vectors[-1, 0])**2 / 2, 1 - eps)

    gap = energies[1] - energies[0]
    width = energies[-1] - energies[0]
    outside = np.setdiff1d(np.arange(1 << n), path)
    off_path = np.linalg.eigvalsh(full[np.ix_(outside, outside)])[0]
    close([energies[0], gap, width, off_path],
          [0., levels[1], 3 * n - 2 + 2 * beta, 2 + levels[1] + levels[2]])
    if gap <= TOL or not 4 * beta / (z * n) - TOL <= gap <= 2 * beta / n + TOL:
        raise AssertionError("Ground-state uniqueness or variational gap bounds")

    v = vectors[path, 1]
    defects = (b @ v)[[0, -1]]
    close(a * defects, gap * np.array([v[0], -v[-1]]))
    lam, modes = np.linalg.eigh(b @ b.T)
    rate = defects @ defects
    close(rate, lam[0] * np.sum(modes[[0, -1], 0]**2))
    if n == 6 and eps == 1 / 11:
        roots = np.sort(np.roots([25, -101, 78, -1]))
        close(gap, roots[0])
        close(25 * gap**3 - 101 * gap**2 + 78 * gap - 1, 0.)
        close(rate, 0.004156373549354)
    print(f"{n} {eps:.9g} {gap:.14g} {width:.10g} {off_path:.13g} {rate:.13g}")


if __name__ == "__main__":
    print("n epsilon gap width off-path reset-rate")
    for size, error in product((4, 6, 8), (1 / 8, 1 / 11, 1e-4)):
        verify(size, error)
    print("All ground-path checks passed.")
