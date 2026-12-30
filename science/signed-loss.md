# Exact phase slots after loss

**With N flagged calls of survival 1/2 and ⌊√N⌋ later adaptive slots, the minimum absolute weight tends to √e, even with coherent storage.**

For N parallel calls to diag(1, exp(iθ)) followed by independent flagged erasures at probability 1/2, keep a noiseless tag for the initial Dicke weight k. Subtract the surviving weight to recover the number of lost ones. Together with the mask this fixes both loss counts. The hth harmonic norm is the autocorrelation at shift h of the weight amplitudes multiplied by the square roots of the two binomial count probabilities. Tilting by the difference of the lost counts bounds this norm by exp(−h²/(2N)) even for arbitrary probes. A smooth envelope of width N^(3/4) around half filling attains the bound asymptotically at h of order √N. Inverting the averaged moments using a signed phase offset common to all M slots gives exact records and outputs. The reflected reciprocal sequence has alternating Fourier signs for large N. Thus the limiting cost is exp(c²/2) for M/√N tending to c positive. Approximate phase extraction alone does not guarantee exact simulation.

## How to check the transfer

Subtract the surviving count from a coherent weight tag. For two weights separated by h, calculate the overlap of the two loss-count laws before averaging over flags.

A Dicke weight tag resolves loss counts without giving the receiver erased strings. The highest harmonic tests signed simulation and the offset grid restores the lower modes. The [full proof in Quantum-Phase-Programming-Cost](https://github.com/GoGoKo699/Quantum-Phase-Programming-Cost/blob/main/science/signed-loss.md) gives the joint argument.

[Learning guide](../learning/README.md) · [Overview](../README.md)
