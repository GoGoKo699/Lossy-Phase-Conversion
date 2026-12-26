# A phase gate as a source of clocks

How many copies of a clock state can replace a batch of unknown phase gates **before the data arrive**? If one measures the gates and records a phase estimate, a later processor must commit to that estimate. A quantum program can retain relative phases instead. The distinction matters even when every call has a fixed chance of disappearing.

## The two devices

Let $`h_0,\ldots,h_{d-1}`$ be distinct integers, with $`d\ge 2`$ fixed. Require the greatest common divisor of all pairwise differences to be one. For each input level $`i`$, fix a survival probability $`0\lt\eta_i\lt1`$ and put $`q_i=1-\eta_i`$. The unknown $`\theta`$ is common to the entire batch and lies on the circle of length $`2\pi`$. Define the channel $`\Phi_\theta`$ by the Kraus operators

```math
S_\theta=\sum_i\sqrt{\eta_i}\,e^{ih_i\theta}|i\rangle\langle i|,
\qquad L_i=\sqrt{q_i}\,|\mathrm{vac}\rangle\langle i|.
```

The output vacuum is orthogonal to every survivor level. A flag reveals a lost position. The label of the lost level stays in the environment. Indeed $`\sum_i L_i^\dagger L_i+S_\theta^\dagger S_\theta=I`$. For common survival this is the ordinary flagged erasure channel after a phase rotation. For unequal survival the flag probability can depend on the input. The tensor power models independent channel uses even on entangled data.

One clock is a qubit in the state

```math
|+_\theta\rangle=(|0\rangle+e^{i\theta}|1\rangle)/\sqrt2 ,
\qquad \omega_\theta=|+_\theta\rangle\langle+_\theta|.
```

All other processing is known, independent of the unknown phase, and can use a common computational basis, noiseless ancillary systems and joint operations. This is a conversion problem for families of devices. It places no energy conservation restriction on the processor. Only the supplied resources encode the unknown phase.

## What success requires

* **Extraction.** Prepare a probe and a retained register, use $`N`$ channels in parallel once and decode. The output state must approach $`\omega_\theta^{\otimes M}`$ in trace distance, uniformly in $`\theta`$.
* **Programming.** Supply $`M`$ clocks and arbitrary new data to one fixed processor. Its data channel must approach $`\Phi_\theta^{\otimes N}`$ in half diamond norm uniformly in $`\theta`$. This tests the whole batch, including inputs entangled with an untouched reference.
* **Channel conversion.** A fixed preprocessing and postprocessing with memory may use the source batch once as a parallel block. The target is again a full parallel channel measured in half diamond norm. The construction also works with all source calls finished before any target input arrives.

Every map is deterministic and trace preserving. A branch of small probability contributes to the error. There is no supplied loss record beyond the physical flags. The counts price channel calls and clock specimens. Workspace, control requirements and the distinction between rates and implementation cost are detailed in [resources](resources.md).

## Reversible rate theorem

Write

```math
a_i=\sqrt{q_i/\eta_i},\qquad
C=\min_{c\in\mathbb R}\max_i \frac{(h_i-c)^2}{a_i^2},
\qquad R=4C.
```

Both directions succeed at $`M=\lfloor RN\rfloor`$ as $`N\to\infty`$. No vanishing-error extraction has $`\limsup M/N\gt R`$, and no vanishing-error programming scheme has $`\liminf M/N\lt R`$. In particular two channels of this form with the same phase variable have optimal target-to-source rate $`R_{\rm source}/R_{\rm target}`$.

An equivalent expression is

```math
R=4\max_{i\ne j}\frac{(h_i-h_j)^2}{(a_i+a_j)^2}.
```

To prove it, the maximum in the definition of $`C`$ is at most $`s^2`$ for some $`c`$ precisely when the intervals $`[h_i-sa_i,h_i+sa_i]`$ share a point, for $`s\ge0`$. The largest left endpoint must be at most the smallest right endpoint. Equivalently $`|h_i-h_j|\le s(a_i+a_j)`$ for all pairs. Thus one pair fixes the rate. Other levels can be essential for recovering the correct phase around the circle.

For qubit charges zero and one at common survival $`\eta`$, the rate becomes $`\eta/(1-\eta)`$. One surviving excitation carries a phase, but counting survivors alone misses the information in coherences between different excitation numbers. The proof matches these coherences across an entire distribution of charges.

## Proof route

1. [Programming](programming.md) chooses a phase convention for the environment in a dilation. For each possible computational input the resulting total charge approaches the same binomial law. Keeping the dilation coherent gives a single processor for all inputs.
2. [Extraction](extraction.md) uses a superposition of populations on the best pair. Loss narrows it to a packet matching the clock distribution. Additional probes resolve the ambiguity from a gap larger than one.
3. [Optimality](limits.md) compares two nearby phases after composing the maps, then proves that a purely classical intermediate record loses the positive rate.

The [fixed-count theorem](fixed-count.md) treats a different noise law in which a uniformly random subset of prescribed size is lost.

[Scientific guide](README.md)
