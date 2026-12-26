# Why the exchange rate is optimal

Small trace errors can change derivatives. To avoid controlling derivatives we compare two actual physical states at nearby phases.

## Clock counts cannot grow by a positive fraction

For $`m`$ pure clocks and phases separated by $`\delta`$, the trace distance is

```math
D_m(\delta)=\sqrt{1-\cos^{2m}(\delta/2)} .
```

This follows by multiplying single-clock overlaps. If $`m_N/N\to s`$ and $`u\ne0`$ is fixed, then

```math
D_{m_N}(u/\sqrt N)\longrightarrow
\sqrt{1-\exp(-su^2/4)} .
```

This limit increases strictly with $`s\ge0`$. Any deterministic transformation of $`m`$ clocks into $`k`$ clocks at uniform trace error $`\epsilon`$ obeys $`D_k(\delta)\le D_m(\delta)+2\epsilon`$ by contractivity and the triangle inequality. Hence it cannot increase the limiting count per $`N`$ at vanishing error. For an unbounded output rate, discard excess clocks first.

## Both converses

Let $`m_N=\lfloor RN\rfloor`$. The [programmer](programming.md) turns $`m_N`$ clocks into the full channel block. Feeding this into any proposed extractor costs at most the programming half diamond error in extra trace distance, because this error includes arbitrary probes and references. An extraction rate above $`R`$ along any subsequence would increase the clock rate.

In the other order, use any proposed programmer and then the [extractor](extraction.md) for $`m_N`$ clocks. A subsequence with a strictly smaller limiting input rate gives the same contradiction. These comparisons apply even if the protocols differ at every block size.

## Convert between devices

Let devices A and B have positive rates $`R_A,R_B`$. Extract $`\lfloor NR_A\rfloor`$ clocks from A. For $`K=\lfloor NR_A/R_B\rfloor`$, the B processor requires at most that many clocks. A trace error in a program adds at most the same half diamond error to its induced channel. Tensor the program with any joint data and reference state and apply contractivity. Thus the total error vanishes. The conversion works even with new data supplied after A's last use.

Conversely, program A, perform any proposed parallel conversion, then extract from B. Preprocessing, reference systems and postprocessing cannot increase the operational channel distance. Taking a subsequence and discarding extra target systems rules out more than $`R_A/R_B`$ target uses per source use at vanishing error. This covers converters that receive target data in advance.

For qubit survivals $`3/4`$ and $`1/2`$ the rates are three and one. A block of $`N`$ uses of the former can replace $`3N`$ of the latter. Both blocks share a single phase.

## Why retaining only a classical estimate fails

Suppose the source calls finish before the new data arrive and only classical information crosses this time boundary. Allow any classical outcome space, randomization and arbitrary processing afterward. There is no preshared quantum system across the cut. A positive channel rate would, by composition, give a measure-and-prepare map from $`m_N`$ clocks to $`k_N`$ clocks with positive finite limiting input and output rates. Extra output clocks can be dropped.

Consider phases zero and $`u/\sqrt N`$. The two record distributions $`P_0,P_1`$ have total variation at most the input trace distance. They have a common submeasure of mass $`w\ge1-D_{m_N}(u/\sqrt N)`$, obtained by taking the smaller density relative to $`P_0+P_1`$. Its mass stays bounded away from zero.

Write $`\Pi_0,\Pi_1`$ for the two ideal output projectors. At each common record the output state $`\sigma`$ must be the same under either hypothesis. Its two infidelities sum to at least

```math
2-\mathrm{Tr}[(\Pi_0+\Pi_1)\sigma]
\ge 1-|\cos(u/(2\sqrt N))|^{k_N}.
```

The inequality follows by diagonalizing the sum of the two rank-one projectors. Integrating the common part and using the ideal projector as a binary test gives

```math
2\epsilon_N\ge w\left(1-|\cos(u/(2\sqrt N))|^{k_N}\right)
```

for uniform output trace error $`\epsilon_N`$. The right side has positive lower limit. A purely classical intermediate record therefore has zero rate for delayed simulation. Classical estimates remain useful for the fixed-size residue register in extraction.

[Scientific guide](README.md) · [Physical resources](resources.md)
