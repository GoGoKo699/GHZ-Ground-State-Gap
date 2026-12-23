# Reproducing the spectral checks

Run [verify.py](verify.py) from the repository root with Python and NumPy. The tested environment used Python 3.12.16 and NumPy 2.3.5.

```bash
python3 -m pip install numpy==2.3.5
OPENBLAS_NUM_THREADS=1 python3 verification/verify.py
```

The script builds dense matrices in the full computational basis, with the mediator index first. Each row reports the model, data size, locality, requested infidelity, actual reduced-state infidelity, first gap, full width and their ratio. A successful run ends with `All finite checks passed.`

## What the tests cover

For three through eight data qubits, the script tests infidelity budgets of 0.125 and 0.002. It checks symmetry, nonpositive off-diagonal entries, ground-state uniqueness, GHZ fidelity and the Chebyshev bound wherever the locality is smaller than the data size.

- **switch** checks both signs of the locked GHZ doublet and the next energy. For odd sizes, a scalar integral recurrence independently checks the field insertion at three energies.
- **qudit** repeats the spectral tests and compares the expanded two-body bus with its positive-square form.
- **equal** checks the two-block construction at locality equal to half the data size rounded up. It verifies unit width and a gap equal to the requested infidelity.
- **grouped** checks all 256 eigenvalues for seven data qubits in blocks of sizes 2, 2, 2 and 1 at locality five. Three independent defects give eight shifted copies of the four-spin switch spectrum.

The switch and qudit examples use a coupling prefactor of 0.1 and a truncation scale of 8 for the qudit. These are illustrative choices for well-resolved gaps in double precision. The uniform proof uses a fixed coupling prefactor at most 0.0001 and qudit scale 256. At scale 256 the script separately tests the inverse inequalities and opposite-endpoint lower bound at energies −1, −0.5 and 0, for three through eight data qubits. The [proofs](../science/README.md) establish the uniform scaling.

For example, at eight spins and budget 0.125 the switch and qudit gaps are close to 0.0073. Their widths are about 21 and 4,379 respectively. Counting the highest mediator levels makes a large difference to the normalized gap. The checks use double precision with absolute spectral tolerance of 1e-9.

## Prescribed ground state

Run the [wall-sector check](check_ground_path.py) with the same NumPy installation.

```bash
OPENBLAS_NUM_THREADS=1 python3 verification/check_ground_path.py
```

For $`n=4,6,8`$ and each of $`\varepsilon=1/8,1/11,10^{-4}`$, this test builds the spin Hamiltonian and the one-wall matrix independently. It compares each sector after the reverse-wall sign change with the shifted exterior power and checks the spectral bounds. For six sites at $`a=1/5`$, the gap is about 0.013039983656364, the width is 16.08, and the lowest energy off the path is about 2.305664007454. The endpoint equations and eigenvalue derivative give the same reset rate of about 0.004156373549354.

The [variational proof](../science/ground-path.md#upper-bound-for-arbitrary-pairs) covers all competing two-site Hamiltonians. The finite calculation tests the attaining chain. The [dynamical checks](https://github.com/GoGoKo699/Local-GHZ-Stabilization/blob/main/verification/README.md) test the same state under endpoint resets.

## Signed path

Run [check_signed_path.py](check_signed_path.py) with NumPy.

```bash
OPENBLAS_NUM_THREADS=1 python3 verification/check_signed_path.py
```

For even sizes 2, 4, 6, 12, 32 and 64 at infidelities $`1/8,1/11,10^{-4}`$, the script checks the row exchange, commutator, norm bounds and [quadratic decay inequality](../science/signed-path.md#controlling-transient-behavior) on the entire orthogonal space. It uses tolerance $`10^{-9}`$.

At six spins and $`\varepsilon=1/11`$, it exponentiates both generators by Taylor expansion and repeated squaring. The squared largest singular values after projection at working time $`8/\gamma`$ are 0.000233268789 and 0.900937069261 for alternating and positive signs, respectively. The script compares both with stored values to absolute tolerance $`10^{-11}`$ and also checks the positive case against the independent spectral formula. The [full spin tests](https://github.com/GoGoKo699/GHZ-Stabilization-Speed-Limit/blob/main/verification/README.md) include jump gains and inputs outside the path.
