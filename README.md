# Lossy Phase Conversion

**Can a bank of noisy phase gates be stored for use on data that arrive later?** Yes. With 75% survival, a batch of $`N`$ gates is asymptotically interchangeable with $`3N`$ clock qubits. Those clocks can run the same batch on new inputs, or they can run $`3N`$ gates with 50% survival.

A clock qubit is $`(|0\rangle+e^{i\theta}|1\rangle)/\sqrt2`$. Each gate applies the same unknown phase to level one and either transmits the qubit or returns a vacuum flag. At fixed survival $`0\lt\eta\lt1`$, the optimal number of clocks per use in both directions is

```math
R=\frac{\eta}{1-\eta}.
```

| Survival | Clocks per use in the large-batch limit |
| --- | ---: |
| 25% | 1/3 |
| 50% | 1 |
| 75% | 3 |
| 90% | 9 |

The [theorem](science/model.md) concerns parallel calls and **vanishing error on the entire batch**, uniformly over the full phase circle. It includes data entangled with an external reference. Each run produces an output. The rates do not describe exact single-shot transformations.

## How it works

**Extract the clocks.** Superpose different excitation counts and retain one coherent count register. Subtract the number of surviving excitations to learn how many disappeared. This leaves a superposition whose weights approach those of a batch of pure clocks. [Extraction proof](science/extraction.md)

**Program a channel.** Use the clocks to assign amplitudes to possible loss records while preserving interference between data strings. A random shift in the mathematical description of the environment makes the required clock distribution nearly identical for every input. [Programming proof](science/programming.md)

**Store the phase.** Keeping only a classical estimate gives zero rate for delayed channel conversion. Even a fixed number of qubits with unlimited classical storage falls short. Any quantum memory dimension that grows without bound suffices for the full rate, with classical storage and unrestricted processing on either side of the delay. [Memory threshold](science/memory.md)

## Beyond equal losses

* For several levels with different survival probabilities, one pair fixes the [exchange rate](science/model.md). Other levels can distinguish phases that look identical on the best pair. The [three-level example](science/resources.md) shows why a small extra group of probes matters.
* If exactly $`t`$ uniformly random positions are lost, the [clock count](science/fixed-count.md) is asymptotic to $`N(N-t)/t`$ when both losses and survivors diverge.

These are resource counts for known joint operations with noiseless ancillary storage. They give no elementary gate complexity or practical speedup guarantee. The [converses](science/limits.md) compare distinguishability at two phases and apply to arbitrary parallel processors within the model.

## Read and reproduce

[Scientific guide](science/README.md) · [Learning bridge](learning/README.md) · [30 milestones](learning/MILESTONES.md) · [Related work](references/RELATED_WORK.md) · [Reader map](llms.txt)

Run with Python 3, NumPy and SciPy from the repository root.

```bash
python3 verification/check_conversion.py
python3 verification/check_limits.py
```

The [finite checks](verification/README.md) compare the processor with direct channel matrices and test clock recovery on specified loss branches. The general rates follow from the analytical proofs.

## Exact phase slots after loss

With N flagged calls of survival 1/2 and ⌊√N⌋ later adaptive slots, the minimum absolute weight tends to √e, even with coherent storage.

A Dicke weight tag resolves loss counts without giving the receiver erased strings. See also [Quantum-Phase-Programming-Cost](https://github.com/GoGoKo699/Quantum-Phase-Programming-Cost). The highest harmonic tests signed simulation and the offset grid restores the lower modes.

[Result and argument](science/signed-loss.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
