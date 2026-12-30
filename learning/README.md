# From a clock reading to a stored gate

A lab can run a phase device today, but a second lab will supply its data tomorrow. What should the first lab save? Try a single equal-superposition input. If it survives, it becomes a clock. If it is lost, only a vacuum flag remains. At survival 75%, repeating this strategy supplies about three quarters of a clock per call. The [optimal collective rate](../science/model.md) is three. Understanding where the other factor of four comes from is a good reason to study the two directions together.

[Thirty milestones](MILESTONES.md) · [Scientific guide](../science/README.md) · [Reproduce the example](../verification/README.md)

## One foundation

Use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), 2018 [author's prepublication text](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf). The sections below provide the language for comparing states and channels. The loss statistics, smoothing argument, rate proof and memory threshold are developed in this repository.

| Read in Watrous | Translate here | Next step |
| --- | --- | --- |
| §§ 2.1.2–2.1.3 on states and reductions | A retained tag is a register. Ignoring the environment means a partial trace. | [Which information a flag carries](../science/model.md) |
| § 2.2.2, Theorem 2.22 on representations | The book's adjoint star is our dagger. Stack the Kraus operators with orthogonal environment labels to form an isometry. | [A coherent processor](../science/programming.md) |
| § 2.3.1 on measurements | A projector can resolve several basis states together. Use one projector per difference of two counts. | [Reading a loss count](../science/extraction.md) |
| § 3.1.1, Theorem 3.4 and § 3.2.1 | Trace distance is half the trace norm of a difference. The book uses unsquared fidelity. Our numerical overlap table squares it. | [Testing two nearby phases](../science/limits.md) |
| § 3.3.2, Definition 3.43 and Proposition 3.44 | The completely bounded trace norm is the diamond norm. Our operational channel error includes a factor of one half. | [Uniform error with an untouched reference](../science/programming.md) |

Sections 1.1.3 and 1.2.2 supply optional background on matrix norms and probability. The local probability estimates needed for the proofs are derived where they are used.

## Two probes and one erased site

Prepare the two-qubit states of weights zero, one and two with equal amplitudes. Attach the initial weight modulo two. With $`z=e^{i\theta}`$, the state after the common phase is

```math
\frac{1}{\sqrt3}\left(
 |00\rangle|0\rangle+
 z\frac{|01\rangle+|10\rangle}{\sqrt2}|1\rangle+
 z^2|11\rangle|0\rangle
\right).
```

Erase the first qubit. Subtract the survivor bit from the tag modulo two, then read only the tag. The two possible values are equally likely.

* A zero reading leaves the survivor proportional to $`|0\rangle+z|1\rangle/\sqrt2`$.
* A one reading leaves it proportional to $`|0\rangle/\sqrt2+z|1\rangle`$ after removing the global phase.

In each branch the survivor still has a relative phase. Measuring its excitation directly would collapse that phase. This is a finite example of the [fixed-count readout](../science/fixed-count.md). It illustrates the mechanism without approximating the large-block rate.

## Three steps from the example to the result

**The surviving distribution matters.** For more probes the two amplitudes become a packet of amplitudes. A count readout narrows the initial range of weights. Its width and shape determine whether the packet can be turned into many independent clocks. Follow M17–M23 for the conditional probability argument.

**The reverse problem is harder than changing the basis.** Tomorrow's data can be in a superposition. The processor must work for all strings at once. Its shift depends only on the environment record in the comparison channel. Tracking both the data and program labels in the joint output lets a scalar error estimate hold for arbitrary coherent inputs. Follow M11–M16.

**The limit needs a test.** Choose two phases whose difference shrinks as the inverse square root of the number of calls. Their clock overlaps have a nontrivial limit. If a converter could beat either rate, combining it with the other direction would make these states easier to distinguish by ordinary processing. M24–M30 take this test through device conversion, memory and correlated losses.

[Project overview](../README.md) · [Milestone map](MILESTONES.md)

## Exact phase slots after loss

Use [John Watrous, *The Theory of Quantum Information* (2018)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), §§2.2–2.3 alongside the existing milestones. Subtract the surviving count from a coherent weight tag. For two weights separated by h, calculate the overlap of the two loss-count laws before averaging over flags.

[Work through the argument](../science/signed-loss.md).
