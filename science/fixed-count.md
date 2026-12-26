# When the loss count is fixed

Conditioning on exactly how many particles disappeared correlates the loss indicators. The independent-loss construction needs a different shift distribution in this setting.

Apply the qubit phase gate with charges zero and one in parallel on $`N`$ sites. Erase a uniformly random subset of exactly $`t`$ sites, independently of the input, replacing them by orthogonal vacuum flags. Set $`m=N-t`$ and assume $`t,m\to\infty`$ in any relative proportion. Define

```math
L=\frac{Nm}{t},\qquad \sigma=\frac{\sqrt L}{2},
\qquad M=\lfloor L\rfloor .
```

The full flagged channel and $`M`$ clocks simulate each other at uniformly vanishing error in the [same norms](model.md). The [two converses](limits.md) apply with phase separation $`u/\sqrt L`$, so extracting a fixed fraction more or programming with a fixed fraction fewer is impossible.

Extraction works for each set of erased positions. Programming simulates the channel including **random** flags. The latter guarantee makes no assertion about diamond error conditional on a prescribed set of positions.

## The sampling estimate

For any basis string with $`k`$ ones let $`l`$ count how many ones are lost. Its likelihood and fluctuations are

```math
H_k(l)=\frac{\binom t l\binom m{k-l}}{\binom Nk},
\quad p=k/N,\quad A=\sqrt{tm/N},
```

```math
\mathbb E l=tp,\qquad
\mathrm{Var}(l)=A^2 p(1-p)\frac{N}{N-1}.
```

This follows by sampling without replacement, with covariance $`-p(1-p)/(N-1)`$ between distinct draws. Here $`A\to\infty`$, $`\sigma=NA/(2t)`$, $`\sigma/N\to0`$ and $`\sigma/m=1/(2A)`$.

Writing $`\varphi`$ for the standard normal density and $`s=l-tp`$, uniformly for $`p`$ in a compact subinterval of $`(0,1)`$ and $`|s|\le BA`$ for fixed $`B`$,

```math
A H_k(l)=
\frac{\varphi(s/(A\sqrt{p(1-p)}))}{\sqrt{p(1-p)}}+o(1).
```

Indeed, Stirling's formula in the three binomials gives fractions $`p+s/t,p-s/m,p`$. The linear entropy terms cancel. With natural logarithms the quadratic term is $`-s^2/(2A^2p(1-p))`$. The cubic remainder is $`O_B(A^3(t^{-2}+m^{-2}))=o(1)`$ since $`A^2\le\min(t,m)`$. The square-root prefactors give $`1/(A\sqrt{2\pi p(1-p)})`$ up to vanishing relative error. This and the variance bound give the central limit by summing on bounded windows and then increasing the window.

## A common distribution for programming

Use the [programming isometry](programming.md) with record $`e`$ consisting of a uniform size-$`t`$ subset and its lost string, and input charge $`H_b=k`$. For fixed $`\epsilon\gt0`$ and independent standard normals $`G,G'`$ independent of the subset, set

```math
r=\mathrm{round}\left(M/2-Nl/t+
\sigma\left[(1-2l/t)G+\epsilon G'\right]\right).
```

The shift law depends only on the record. We show that $`x=k+r`$ approaches the clock law in total variation when $`\epsilon`$ decreases sufficiently slowly.

Along any sequence with $`p\to v`$, $`l/t\to v`$ in probability. The variable $`(k-Nl/t)/\sigma=-2s/A`$ converges in law to a centered normal of variance $`4v(1-v)`$ for interior $`v`$. At either endpoint it goes to zero in mean square. Adding $`(1-2l/t)G`$ gives a standard normal limit throughout since $`4v(1-v)+(1-2v)^2=1`$.

For fixed $`\epsilon`$, adding $`\epsilon G'`$ upgrades the convergence to total variation relative to a normal of variance $`1+\epsilon^2`$. The smoothed densities converge pointwise by testing weak convergence against a translated Gaussian density. They integrate to one, so integrating their minimum with the limit density gives convergence in $`L^1`$. This is uniform in $`k`$ by taking a convergent subsequence of $`k/N`$ from any proposed counterexample. Rescaling, translating and rounding contract total variation. The variance change from $`1+\epsilon^2`$ to one costs $`O(\epsilon^2)`$. Rounding a normal of variance $`L/4`$ about $`M/2`$ gives the binomial law up to vanishing error by the [binomial estimate](programming.md).

For each block choose $`\epsilon=1/j`$ minimizing the maximum distance to the binomial law over inputs, among $`1\le j\le N`$. This uses only known parameters. For every fixed $`j`$ the limiting upper bound is $`O(j^{-2})`$, hence the minimum tends to zero. The orthogonal-column bound gives the full diamond guarantee. Before Gaussian correction the centers are spaced by $`N/t`$, which diverges for a vanishing loss fraction.


## Extracting the clock

Use the [tagged symmetric probe](extraction.md) with equal initial amplitudes on the integer weights in $`J=[N/2-w,N/2+w]`$, where $`w=\sqrt{N\sigma}`$. The initial register may store weight modulo $`t+1`$ because the difference from the survivor weight is between zero and $`t`$. Subtract the survivor weight coherently modulo the same modulus as the stored tag. Reading that difference gives $`l`$ and lets us relabel each survivor Dicke vector of weight $`k-l`$ by $`k`$. The result has coherent amplitudes proportional to $`\sqrt{H_k(l)}e^{ik\theta}`$ on $`J`$. This likelihood also holds for a fixed set of erased sites because each initial weight state is symmetric.

First normalize on all $`0\le k\le N`$. The identity

```math
\sum_{k=0}^N H_k(l)=\frac{N+1}{t+1}
```

follows by taking a uniform random Bernoulli parameter on $`[0,1]`$ for $`N`$ independent bits conditional on that parameter. The total and subset counts are separately uniform by the beta integral. Given the total, the subset likelihood is $`H_k(l)`$.

Put $`b_l=\mathrm{round}(Nl/t)`$. Whenever $`l/t\to1/2`$ and $`(k-b_l)/\sigma\to y`$ with $`y`$ finite, we have $`s/A\to-y/2`$. The sampling estimate gives

```math
\sigma\frac{t+1}{N+1}H_k(l)\longrightarrow\varphi(y).
```

The left hand side is a probability density on cells of width $`1/\sigma`$ indexed by $`k`$, centered at $`(k-b_l)/\sigma`$. Its integral is one. Pointwise convergence gives convergence in $`L^1`$ by the same minimum argument, so the masses approach a rounded normal in total variation.

For the actual prior on $`J`$, $`l/t\to1/2`$ in probability and $`(k-b_l)/\sigma`$ is tight by the sampling variance bound. The distance of the initial uniform weight to either edge divided by $`\sigma`$ tends to infinity in probability since $`w/\sigma\to\infty`$. Thus with high probability $`b_l`$ lies many standard deviations inside $`J`$. Truncating and renormalizing then changes the full posterior by vanishing total variation. Formally the deterministic convergence just proved holds on every sequence with these two typical properties, hence in probability for the sampled branches.

Translate the coherent weights by $`\lfloor M/2\rfloor-b_l`$. The rounded normal matches the clock binomial masses up to vanishing total variation, since $`M/4\sim\sigma^2`$ and a bounded center shift is negligible on this scale. The valid-range projection, deterministic fallback and overlap bound of [extraction](extraction.md) finish the proof.

A fixed number of losses or survivors falls outside this argument. The diverging quantity $`A`$ is needed for the local approximation in both directions.

[Scientific guide](README.md) · [Related work](../references/RELATED_WORK.md)
