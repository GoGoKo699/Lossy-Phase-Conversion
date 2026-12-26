# Programming the parallel channel with clocks

[Overview](README.md) · [Model](model.md) · [Clock extraction](extraction.md)

## Claim

Write $`\Phi_\theta`$ for the channel with survivor Kraus operator $`\mathrm{diag}(\sqrt{\eta_i}e^{ih_i\theta})`$ and loss Kraus operators $`\sqrt{q_i}|\mathrm{vac}\rangle\langle i|`$. The alphabet has fixed finite size $`d`$, $`h_i\in\mathbb Z`$ and $`0\lt q_i=1-\eta_i\lt 1`$. Fix a minimizing real $`c`$ in

```math
a_i=\sqrt{q_i/\eta_i},\qquad
C=\min_{u\in\mathbb R}\max_i\frac{(h_i-u)^2}{a_i^2},
\qquad R=4C,\qquad M=\lfloor RN\rfloor .
```

There is a deterministic processor independent of $`\theta`$ which, given $`M`$ copies of $`|+_\theta\rangle=(|0\rangle+e^{i\theta}|1\rangle)/\sqrt2`$, induces a channel $`\widehat\Phi_{N,\theta}`$ satisfying

```math
\sup_{\theta\in\mathbb R/(2\pi\mathbb Z)}
\big\|\widehat\Phi_{N,\theta}-\Phi_\theta^{\otimes N}\big\|_\diamond
=O(N^{-1/16}).
```

This also bounds the half diamond norm used in the [model](model.md). The constants may depend on the fixed model. If $`C=0`$, every charge is the same and the survivor phase cancels in the channel. We can implement it exactly without clocks. Assume henceforth $`C\gt 0`$. This direction needs no condition on the greatest common divisor of the charge differences.

The idea is to use the lost symbols to estimate the input charge. A random correction makes the estimation error have almost the same law for every input string. We will use that common law to assign clock amplitudes coherently to loss records.

## A random shift determined by the record

For a basis string $`b=(b_1,\ldots,b_N)`$ let $`H_b=\sum_j h_{b_j}`$. A record $`e`$ lists the lost positions and their symbols. It labels an internal environment register that the processor will create and discard. Write $`\ell_j`$ for the loss indicator. On input $`b`$, the indicators are independent with probabilities $`q_{b_j}`$. Write $`y_b(e)`$ for the output string with vacua at the lost positions. We sum over compatible records only. Their probabilities are

```math
p_b(e)=\prod_{j:\ell_j=1}q_{b_j}\prod_{j:\ell_j=0}\eta_{b_j}.
```

Define

```math
T(e)=Nc+\sum_{j:\ell_j=1}\frac{h_{b_j}-c}{q_{b_j}},\qquad
V_i=(h_i-c)^2\frac{\eta_i}{q_i}\le C .
```

Each term $`(h_i-c)(1-\ell_j/q_i)`$ of $`H_b-T`$ has mean zero and variance $`V_i`$ when $`b_j=i`$. For each lost position of type $`i`$ add a centered Gaussian of variance $`(C-V_i)/q_i`$, allowing zero variance. Add a further centered Gaussian of variance $`N^{3/4}`$. All draws are independent given the record. Write $`W`$ for their sum and set

```math
r=\left\lfloor M/2-T(e)+W+1/2\right\rfloor,\qquad
x=H_b+r.
```

The conditional probabilities $`s_e(r)`$ depend only on $`e`$. They are positive for every integer by the final Gaussian. Denote the law of $`x`$ by

```math
Q_b(x)=\sum_e p_b(e)s_e(x-H_b).
```

Integrality of $`H_b`$ lets us move it inside the rounding. Thus $`x`$ is the rounded sum of $`M/2`$, the final Gaussian and $`N`$ independent increments. For type $`i`$ an increment is

```math
U_j=(h_i-c)(1-\ell_j/q_i)+\ell_j\sqrt{(C-V_i)/q_i}\,G_j,
```

where $`G_j`$ is an independent standard normal. The conditional mean of the second term is zero given $`\ell_j`$. Hence each increment has mean zero, variance $`V_i+C-V_i=C`$ and uniformly bounded absolute third moment.

## Matching the clock probabilities

Let $`B_M(x)=2^{-M}\binom{M}{x}`$ on $`0\le x\le M`$ and zero elsewhere. We prove

```math
\max_b\|Q_b-B_M\|_1=O(N^{-1/8}).
```

First work before rounding. Let $`f`$ be the final Gaussian density with standard deviation $`\tau=N^{3/8}`$. Taylor expansion with integral remainder gives

```math
\|f(\cdot-u)-f+u f'-u^2 f''/2\|_1
\le |u|^3\|f'''\|_1/6,\qquad
\|f'''\|_1=O(\tau^{-3}).
```

Replace one increment at a time by an independent $`\mathcal N(0,C)`$ variable. Taking expectations cancels the terms through order two. Convolution with all remaining variables contracts the density difference in $`L^1`$. Each replacement therefore costs $`O(\tau^{-3})`$, uniformly in the string. The resulting $`L^1`$ error is $`O(N\tau^{-3})=O(N^{-1/8})`$. The comparison Gaussian has mean $`M/2`$ and variance $`NC+N^{3/4}`$.

Changing this variance to $`M/4`$ costs $`O(N^{-1/4})`$. Indeed, for a Gaussian density $`f_v`$ of variance $`v`$ and fixed mean, $`\|\partial_v f_v\|_1=\mathbb E|G^2-1|/(2v)`$ for a standard normal $`G`$. Integrate between the two variances, both of order $`N`$. Rounding contracts the distance.

For completeness, the rounded Gaussian of variance $`M/4`$ differs from $`B_M`$ by $`O(M^{-1/4})`$ in $`\ell^1`$. On $`|z|=|x-M/2|\le M^{5/8}`$, Stirling's formula and expansion of the binary entropy at one half give

```math
\log B_M(x)
=-\tfrac12\log(\pi M/2)-2z^2/M
+O(M^{-1}+z^2/M^2+z^4/M^3).
```

The remainder is $`O(M^{-1/2})`$. The Gaussian log density varies by $`O(M^{-3/8})`$ across each such unit cell, so the relative error there is $`O(M^{-3/8})`$. Outside, Chebyshev's inequality bounds both tails by $`O(M^{-1/4})`$, allowing half a unit for rounding. This proves the claimed uniform estimate.

## A single isometry for all inputs

In the symmetric clock basis $`|x\rangle`$ of normalized weight states, the program is $`\sum_{x=0}^M\sqrt{B_M(x)}e^{ix\theta}|x\rangle`$. On each data and program basis pair use

```math
|b\rangle|x\rangle\longmapsto
\sum_e
\sqrt{\frac{p_b(e)s_e(x-H_b)}{Q_b(x)}}
\,|y_b(e)\rangle\,|e,x-H_b\rangle .
```

Every column has norm one since $`Q_b(x)\gt 0`$. The output string and record together recover $`b`$. The last label $`r`$ then recovers $`x=H_b+r`$. Distinct columns have disjoint supports, proving isometry. Discard the record and shift registers. In particular, the processor retains no extra copy of $`x`$, which would destroy coherences between different surviving charges. Extend to a channel on all clock inputs by mapping the orthogonal complement of the symmetric subspace to a fixed output after a subspace projection.

Only $`M+1`$ clock weights occur. The possible shifts lie from $`-N\max_i h_i`$ to $`M-N\min_i h_i`$, and there are at most $`(d+1)^N`$ records in total. The Gaussian laws only specify amplitudes through cell probabilities. The processor is finite dimensional and requires no postselection. This construction gives no gate complexity bound.

## Uniform error with a reference system

An ideal dilation $`F_\theta`$ on the data is

```math
|b\rangle\longmapsto
\sum_e\sum_{r\in\mathbb Z}
\sqrt{p_b(e)s_e(r)}\,e^{i(H_b+r)\theta}
|y_b(e)\rangle|e,r\rangle .
```

Only this comparison uses an unbounded shift register. For fixed $`e,r`$ the phase differs from the survivor phase by $`e^{i(r+\sum_{j:\ell_j=1}h_{b_j})\theta}`$, which depends only on the environment labels. It cancels on tracing them out, and $`\sum_r s_e(r)=1`$ gives precisely the desired channel.

Embed the actual dilation $`A_\theta`$ with the program inserted in this same space by padding with zeros. Its amplitudes equal the ideal ones times $`\sqrt{B_M(H_b+r)/Q_b(H_b+r)}`$, including zero outside the clock range. Error columns for distinct strings are orthogonal since the joint labels recover $`b`$. Grouping the squared amplitude differences by $`x=H_b+r`$ gives the squared Hellinger error in each column, using the convention without a factor of $`1/2`$. Thus the squared operator norm is

```math
\begin{aligned}
\|A_\theta-F_\theta\|^2
&=\max_b\sum_{x\in\mathbb Z}
  \big(\sqrt{B_M(x)}-\sqrt{Q_b(x)}\big)^2\\
&\le\max_b\|B_M-Q_b\|_1=O(N^{-1/8}).
\end{aligned}
```

Tensoring the isometries with an identity on any reference preserves this bound. With those identities implicit, set $`D=A_\theta-F_\theta`$. For any joint operator $`X`$,

```math
\|A_\theta X A_\theta^\dagger-F_\theta X F_\theta^\dagger\|_1
=\|D X A_\theta^\dagger+F_\theta X D^\dagger\|_1
\le 2\|D\|\|X\|_1.
```

Partial trace contracts the trace norm. Taking the supremum over references and $`\|X\|_1=1`$ proves the diamond bound uniformly around the full circle.
