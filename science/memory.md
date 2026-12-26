# How much quantum memory must wait for the data?

Suppose all source calls are over before the target data arrive. A classical record of unrestricted size and a quantum system of dimension at most $`D_N`$ are the only information that can cross the delay. In particular there is no earlier entangled pair with a half waiting at the receiver outside this budget. Temporary working space on either side remains unrestricted. Both devices obey the [independent loss model](model.md).

**Any diverging quantum dimension suffices for the full conversion rate. Conversely, a positive lower limiting rate with vanishing error requires $`D_N\to\infty`$.** This includes arbitrary classical side information. The distinction is between a bounded quantum memory and one that grows, however slowly. It concerns the delay alone, separately from the protected tag used during interrogation.

## Upper bound by storing residual excitations

By [extraction](extraction.md) and [programming](programming.md) it suffices to compress and restore $`m`$ ideal clocks with $`m`$ proportional to $`N`$. Any initial or final approximation adds at most its own error by contractivity. The construction uses the localization idea in [quantum population coding](../references/RELATED_WORK.md).

Let $`d_m=\min(D_N,m)`$ and use $`r=\lceil m/\sqrt{d_m}\rceil`$ clocks for a pilot. Thus $`r\to\infty`$ and $`r=o(m)`$. Split them as evenly as possible between Pauli X and Y measurements. Their two sample means estimate the real and imaginary parts of $`z=e^{i\theta}`$ with combined mean square error $`O(1/r)`$. Project to the unit circle to obtain $`\widehat z`$ with at most four times that error. Retain the two counts, costing $`O(\log m)`$ classical bits.

Rotate the second level of the remaining $`s=m-r`$ clocks by $`\overline{\widehat z}`$. In the X basis the expected number of minus signs, averaged over the pilot, is

```math
s\,\mathbb E|z-\widehat z|^2/4=O(m/r).
```

Within the symmetric subspace keep the span of the weight vectors with fewer than $`D_N`$ minus signs. The projection fails with probability $`p=O(m/(rD_N))=o(1)`$ by Markov's inequality. Encode the projected vector isometrically and send a fixed fallback on failure. For each pilot outcome, a normalized projection of the pure state is at trace distance equal to the square root of its failure probability. Averaging and allowing the fallback gives error at most $`\sqrt p+p`$. The decoder expands the memory and undoes the rotation.

To restore the missing clocks, translate the computational Dicke weight by $`\lfloor r/2\rfloor`$ into the symmetric basis of $`m`$ clocks. This is an isometry, and its phase change is global. The translated binomial and the target binomial approach each other in total variation. Indeed their mean difference is at most one half and their variance ratio tends to one, so the [rounded normal comparisons](programming.md) give this conclusion. The square-root overlap bound in [extraction](extraction.md) finishes the recovery.

## A bounded dimension cannot carry a positive rate

Suppose along a subsequence the dimension is at most a fixed $`D`$. By programming the source and extracting from the target, any positive rate would give compression from $`m/N\to a\gt0`$ clocks to $`k/N\to b\gt0`$ clocks across the same delay. We can discard extra outputs to arrange a finite $`b`$. This composition is valid because the target extraction probe can be supplied after the delay.

Pick $`D+1`$ distinct real numbers $`u_i`$, starting at $`u_0=0`$, in a sufficiently short fixed interval. At phases $`u_i/\sqrt N`$ the classical record distributions $`P_i`$ have a common submeasure of mass at least one half for all large $`N`$. Indeed take the minimum of their densities relative to their sum. Its mass is at least

```math
1-\sum_{i=1}^D\|P_i-P_0\|_{\mathrm{TV}}
\ge 1-\sum_{i=1}^D D_m(u_i/\sqrt N).
```

The [clock distance formula](limits.md) lets us make the limiting sum less than one half, even for large fixed $`D`$.

Write $`\phi_i`$ for the ideal pure target vectors and $`G_N`$ for their Gram matrix. After removing individual global phases the entries tend to

```math
G_{ij}=\exp[-b(u_i-u_j)^2/8].
```

This matrix is strictly positive definite. Its quadratic form integrates the squared modulus of a sum of distinct exponentials against a strictly positive Gaussian density. Vanishing would force that sum to vanish identically and hence all coefficients to vanish by differentiating at zero and using the Vandermonde determinant. Thus $`\lambda_{\min}(G_N)`$ is bounded below by a positive constant.

Fix any shared classical record. Let $`V`$ be a decoder isometry into output and environment and $`P=VV^\dagger`$ its range projection, of rank at most $`D`$. The maximum achievable overlap with the target projector for input hypothesis $`i`$ is

```math
f_i=\|(\langle\phi_i|\otimes I)V\|^2
=\max_{\|e_i\|=1}\|P(\phi_i\otimes e_i)\|^2 .
```

The second equality takes the adjoint. For maximizing environment vectors put $`v_i=\phi_i\otimes e_i`$. Their Gram matrix is at least $`\lambda_{\min}(G_N)I`$ because it is the entrywise product of $`G_N`$ with a positive correlation matrix of unit diagonal. Equivalently this product is the compression of $`G_N\otimes I`$ under the isometry $`|i\rangle\mapsto|i\rangle e_i`$.

There is a unit linear dependence $`\alpha`$ among the $`D+1`$ projected vectors $`Pv_i`$. Consequently

```math
\lambda_{\min}(G_N)
\le\left\|\sum_i\alpha_i v_i\right\|^2
=\left\|\sum_i\alpha_i(I-P)v_i\right\|^2
\le\sum_i(1-f_i).
```

This bound holds at every common record. Integrating against the common submeasure gives a positive lower bound on the sum of output infidelities. Each infidelity is bounded by the trace error by testing the corresponding ideal projector. Uniformly vanishing error is impossible.

[Resources](resources.md) · [Scientific guide](README.md)
