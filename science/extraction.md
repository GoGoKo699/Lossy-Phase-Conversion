# Extracting phase qubits at the boundary

[Overview](README.md) · [Model](model.md) · [Programming](programming.md)

## Claim

Assume the shared-vacuum model with fixed $`d\ge 2`$, $`0\lt\eta_i\lt 1`$, and distinct integer charges whose differences have gcd one. Write $`|+_\theta\rangle=(|0\rangle+e^{i\theta}|1\rangle)/\sqrt2`$. There is a deterministic protocol using $`N`$ parallel calls whose output $`\rho_{N,\theta}`$ satisfies

```math
\sup_{\theta}\frac12\left\|\rho_{N,\theta}-
  (|+_\theta\rangle\langle+_\theta|)^{\otimes M}\right\|_1\longrightarrow 0,
\qquad M=\lfloor RN\rfloor,\qquad R=4C.
```

The main probe uses two levels. Its surviving coherence gives a broad distribution of phase exponents, possibly spaced several integers apart. A small independent set of probes supplies the missing residues. All inputs can be prepared before any output is read.

## Choose the levels

Write $`q_i=1-\eta_i`$, $`a_i=\sqrt{q_i/\eta_i}`$ and $`C=\min_c\max_i(h_i-c)^2/a_i^2`$. For $`t\ge 0`$ the intervals $`[h_i-ta_i,h_i+ta_i]`$ intersect jointly exactly when they intersect pairwise, by comparing the largest left endpoint with the smallest right endpoint. Thus

```math
\sqrt C=\max_{i,j}\frac{|h_i-h_j|}{a_i+a_j}.
```

Relabel a maximizing pair as $`0,1`$ with $`g=h_1-h_0\gt 0`$. Set

```math
p=\frac{a_1}{a_0+a_1},\qquad
I=\frac{a_1^2}{p}+\frac{a_0^2}{1-p}=(a_0+a_1)^2,
\qquad \frac{g^2}{I}=C.
```

This choice minimizes the displayed sum defining $`I`$ over $`0\lt p\lt 1`$. Its role is to maximize the uncertainty in the initial number of ones that remains after observing losses.

## Resolve the phase around the whole circle

Put $`z=e^{i\theta}`$. For each $`i\ne 0`$ use two groups of $`m=\lfloor\sqrt N/(2(d-1))\rfloor`$ calls with input $`(|0\rangle+|i\rangle)/\sqrt2`$. This leaves $`n=N-2(d-1)m`$ main calls. We work for sufficiently large $`N`$ and may output a fixed state for smaller sizes.

Measure Pauli $`X`$ and $`Y`$ respectively in the ordered basis $`(0,i)`$, assigning zero to the vacuum. The complex sum of sample means, real part from $`X`$ and imaginary part from $`Y`$, divided by $`\sqrt{\eta_0\eta_i}`$, has mean $`z^{h_i-h_0}`$ and mean squared error at most $`2/(m\eta_0\eta_i)`$. This includes every erased trial. Project the estimate to a nearest unit complex number $`u_i`$, breaking ties arbitrarily. This at most doubles its distance to the true point.

Since every difference is a difference of two gaps from level zero, the gcd assumption gives fixed integers $`b_i`$ with $`\sum_{i\ne0}b_i(h_i-h_0)=1`$. Telescoping products on the unit circle gives

```math
\widehat z=\prod_{i\ne0} u_i^{b_i},\qquad
\sup_\theta\mathbb E|\widehat z-z|
\le \sum_{i\ne0}|b_i|\sqrt{\frac{8}{m\eta_0\eta_i}}\longrightarrow 0.
```

Prepare a single auxiliary register in

```math
|A(\widehat z)\rangle=g^{-1/2}\sum_{r=0}^{g-1}\widehat z^{\,r}|r\rangle.
```

Its trace distance to $`|A(z)\rangle`$ is bounded by the vector norm difference, at most $`(g-1)|\widehat z-z|`$. We can analyze the ideal register and add a uniformly vanishing error by contractivity and convexity. Only fixed powers of the estimate occur. For $`g=1`$ the pilot can be omitted.

## Read losses without disturbing the surviving superposition

We use the tagged Dicke construction from **Quantum-Erasure-Budget-Metrology** and the two-arm loss likelihood of Demkowicz-Dobrzański et al. See [related work](../references/RELATED_WORK.md) for attribution. Here we derive the conditional state for the shared vacuum explicitly.

Take the integer interval $`J_n=\{k\in[0,n]\cap\mathbb Z: |k-np|\le n^{2/3}\}`$. Write $`|D^n_k\rangle`$ for the normalized uniform superposition of binary strings of Hamming weight $`k`$. Prepare the main inputs and one noiseless register in

```math
\frac{1}{\sqrt{|J_n|}}\sum_{k\in J_n}
|D^n_k\rangle_{\mathrm{in}}|k\rangle_{\mathrm{tag}} .
```

The tag holds the initial number of ones and costs $`t=\lceil\log_2(n+1)\rceil`$ protected qubits across the calls.

Test each output for vacuum and collect the $`u`$ survivors in their original order. Subtract their Hamming weight coherently from the tag. This can be done by one controlled decrement modulo $`2^t`$ for each survivor in level one, leaving the survivor string unchanged. Measure the resulting tag. For every compatible string its value is the number $`\ell_1`$ of erased ones, since the difference is nonnegative and at most $`n`$. The number of erased zeros is $`\ell_0=n-u-\ell_1`$. Retain the counts $`e=(\ell_0,\ell_1)`$. This procedure measures only the difference of the two weights. The individual erased labels stay in the environment.

To see why the conditional state is pure, fix the erased positions and any assignment of the hidden labels with these counts. For initial weight $`k`$, put $`w=k-\ell_1`$. Every survivor string of weight $`w`$ has exactly one completion with that assignment. Thus after subtraction the unnormalized image of $`|D^n_k\rangle|k\rangle`$ in this Kraus branch is

```math
\sqrt{\frac{\binom u w}{\binom n k}
 q_1^{\ell_1}q_0^{\ell_0}\eta_1^{w}\eta_0^{u-w}}
\,z^{h_0u+gw}|D^u_w\rangle|\ell_1\rangle ,
\qquad 0\le w\le u,
```

and zero otherwise. This expression depends on the assignment and positions only through the counts. Consequently the full branch vectors, summed coherently over initial weights, coincide for every detailed record with the same counts after collecting the survivors. Adding their density matrices multiplies a single rank-one matrix by the multiplicity. We can discard the position record.

For probabilities we can treat the initial number of ones $`K`$ as uniform on $`J_n`$, since distinct feasible weights give orthogonal survivor vectors. There are $`\binom n{\ell_1}\binom{n-\ell_1}{\ell_0}`$ detailed records with these counts, and

```math
\binom n{\ell_1}\binom{n-\ell_1}{\ell_0}
\frac{\binom u{k-\ell_1}}{\binom n k}
=\binom k{\ell_1}\binom{n-k}{\ell_0}.
```

Hence given $`K=k`$ the counts have independent binomial laws with parameters $`(k,q_1)`$ and $`(n-k,q_0)`$. The conditional weights are

```math
\pi_e(k)\propto \mathbf 1_{J_n}(k)
\binom{k}{\ell_1}q_1^{\ell_1}\eta_1^{k-\ell_1}
\binom{n-k}{\ell_0}q_0^{\ell_0}\eta_0^{n-k-\ell_0},
```

with impossible counts assigned zero. Apply a known isometry on the symmetric subspace taking $`|D^u_w\rangle`$ to $`|w+\ell_1\rangle`$. Since $`h_0u+gw=gk+(h_0u-g\ell_1)`$, up to a common phase this yields

```math
|\psi_e(z)\rangle=\sum_k\sqrt{\pi_e(k)}\,z^{gk}|k\rangle .
```

## The conditional weights on the square root scale

Let $`k_e`$ be any mode of $`\pi_e`$. We show that the centered weights have Gaussian shape with variance parameter $`n/I`$. All probabilities here refer to the classical joint law of $`K,e`$, which is independent of $`\theta`$.

The ratios $`\ell_1/n,\ell_0/n`$ converge in probability to $`pq_1,(1-p)q_0`$ by the binomial variance bound. Thus with probability tending to one the entire interval is feasible and all denominators below are bounded below by a positive constant times $`n`$. Extend the adjacent log ratio to real $`k`$ across this interval by

```math
\begin{aligned}
L(k)&=\log\frac{\eta_1(k+1)(n-k-\ell_0)}
                      {\eta_0(k+1-\ell_1)(n-k)},\\
L'(k)&=-\frac{\ell_1}{(k+1)(k+1-\ell_1)}
        -\frac{\ell_0}{(n-k)(n-k-\ell_0)} .
\end{aligned}
```

At consecutive weights $`L(k)=\log(\pi_e(k+1)/\pi_e(k))`$. Since $`k/n\to p`$ uniformly there, $`nL'(k)\to -I`$ uniformly in probability. Also $`\sqrt n L(K)`$ is bounded in probability. Indeed, replacing the counts by their conditional means gives $`L(K)=O(1/n)`$ in that expression, and deviations of order $`\sqrt n`$ change the logarithm by order $`1/\sqrt n`$.

For each fixed $`B`$, the chance that $`K`$ is within $`B\sqrt n`$ of either boundary is $`O(Bn^{-1/6})`$. With arbitrarily high probability, the slope is at most $`-I/(2n)`$ and $`|L(K)|\le B/\sqrt n`$ for sufficiently large fixed $`B`$. The sign crossing then lies within $`2B\sqrt n/I`$ of $`K`$ whenever that neighborhood fits. Thus the mode is interior with both boundary distances divided by $`\sqrt n`$ diverging in probability.

At an interior mode $`L(k_e-1)\ge0\ge L(k_e)`$, so the two absolute values are bounded by a constant times $`1/n`$ with high probability. Summing adjacent log ratios in either direction gives, uniformly for $`|s|\le B\sqrt n`$,

```math
\log\frac{\pi_e(k_e+s)}{\pi_e(k_e)}
=-\frac{Is^2}{2n}+o_{\Pr}(1).
```

Indeed the slope error accumulates at most $`s^2\sup_k|nL'(k)+I|/n`$, plus a rounding term of order $`|s|/n`$. Over the entire support the slope bound gives a ratio at most $`\exp[-I|s|(|s|-1)/(4n)]`$. Consequently the sum of ratios divided by $`\sqrt n`$ tends in probability to $`\sqrt{2\pi/I}`$ by Riemann sums with Gaussian tails. This proves both the local limit

```math
\sqrt n\,\pi_e(k_e+s)=\sqrt{\frac{I}{2\pi}}\,
e^{-Is^2/(2n)}+o_{\Pr}(1)
```

on each such window and vanishing tail mass in probability as the window multiplier grows. Here $`o_{\Pr}(1)`$ denotes a quantity tending to zero in probability.

## Fill the residues and output exactly M qubits

Set $`b=\lfloor M/2\rfloor`$. Reversibly relabel the pair of registers by the distinct integers

```math
j=b+g(k-k_e)+r,\qquad 0\le r\lt g .
```

With the ideal auxiliary state the amplitudes become $`\sqrt{P_e(j)}z^j`$ up to a common phase, with $`P_e(j)=\pi_e(k_e+\lfloor(j-b)/g\rfloor)/g`$. The target in the normalized Dicke basis has these phases and the binomial probabilities $`B_M(j)=2^{-M}\binom Mj`$ on $`0\le j\le M`$, zero elsewhere.

For $`|j-b|\le B\sqrt n`$, the local limit gives

```math
\sqrt n\,P_e(j)=\frac{1}{\sqrt{2\pi C}}
 e^{-(j-b)^2/(2Cn)}+o_{\Pr}(1)
```

uniformly, since rounding changes the scaled argument by at most $`1/\sqrt n`$. On this window Stirling's formula gives

```math
\log B_M(j)=-\tfrac12\log(\pi M/2)-2(j-M/2)^2/M+O_B(M^{-1}).
```

This yields the same expansion for $`\sqrt n\,B_M(j)`$ with deterministic vanishing error, because $`M/(4n)\to C`$ even after paying for the pilot. Summing on the window and using the preceding tail bound and Chebyshev's inequality for the binomial outside it gives $`\|P_e-B_M\|_{\mathrm{TV}}\to0`$ in probability.

Here total variation is half the sum of absolute probability differences.

Only finitely many labels are needed. Use the union of both supports, encoding negative integers by an offset. Project onto the whole valid range $`[0,M]`$ without reading $`j`$. On success map each valid label coherently to its normalized $`M`$-qubit Dicke vector. On failure output a fixed $`M`$-qubit state. This trace-preserving operation maps the ideal binomial vector exactly to the target. By contractivity the conditional trace distance is at most

```math
\sqrt{1-\left(\sum_j\sqrt{P_e(j)B_M(j)}\right)^2}
\le \sqrt{2\|P_e-B_M\|_{\mathrm{TV}}}.
```

The inequality uses $`\sqrt{uv}\ge\min(u,v)`$. The bound is phase independent and never exceeds $`\sqrt2`$, so its expectation vanishes. Adding the pilot error proves the claim uniformly, with every record retained in the average.

The only channel uses are the $`N`$ parallel calls. During those calls the only protected quantum memory is the $`\lceil\log_2(n+1)\rceil`$-qubit tag. The known state preparations, count-dependent isometries and output qubits use the allowed noiseless operations and ancillas. The integer register needs only $`O(\log N)`$ qubits since the union fits in a range of length $`O(N)`$. This existence proof gives no gate complexity bound.
