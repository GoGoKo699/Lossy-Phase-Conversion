# Finite checks of clock conversion

[Project overview](../README.md) · [Theorem and proofs](../science/README.md)

Run the verifier from the repository root with Python 3, NumPy and SciPy.

```bash
python3 verification/check_conversion.py
python3 verification/check_limits.py
```

The calculation uses double precision and no random sampling. It was tested with Python 3.12, NumPy 2.3.5 and SciPy 1.17.0. Each identity uses an entrywise absolute tolerance of $`5\times10^{-11}`$ and zero relative tolerance. A failed check raises an exception. The first script’s final line reports the number of distinct identities and the largest absolute residual across repeated evaluations.

## Channel and rate

For charges $`h=(0,1,3)`$ and survival probabilities $`\eta=(0.5,0.2,0.8)`$, the maximizing charges are 0 and 3. Their optimal upper occupancy is $`p=1/3`$. The verifier checks that the extremal intervals meet at $`c=2`$ and that the conditional type curvature gives the same charge variance $`C=4`$. This yields $`R=16`$ clocks per call. Three equal-survival qubit examples also check $`R=\eta/(1-\eta)`$.

## Programming two calls

The data space has dimension 9. The symmetric subspace of 32 clocks has 33 weights. The verifier constructs all 297 input columns of one sparse processor and checks that their Gram matrix is the identity. At phases $`0`$, $`0.713`$ and $`2\pi-0.29`$ it then checks the following.

- The tensor products of physical Kraus matrices and the ideal dilation give equal Choi matrices.
- The physical, ideal and programmed channels each preserve trace.
- The difference of the programmed and ideal dilations has orthogonal columns. Their squared norms agree with the classical errors below, so the largest column norm agrees with the largest singular value.

```math
d_b^2=\sum_{x=0}^{32}\left(\sqrt{Q_b(x)}-\sqrt{B_{32}(x)}\right)^2
+\Pr_{Q_b}\{x\notin[0,32]\}.
```

The processor uses shifts $`-6\le r\le32`$. For each loss record the ideal shifts outside this range share a common environment vector across compatible input words, apart from the input charge phase already factored out. Its norm comes from the two Gaussian tails. One extra coordinate per record therefore preserves both the ideal channel and the error Gram matrix. The observed operator norm is about $`0.29926277`$. This is a dilation error at two calls. The script does not compute the diamond norm.

## Extraction and phase aliases

For four calls the verifier starts from the tagged superposition on the finite band $`k=0,1,2,3`$. It fixes two erased positions and sums the density matrices for both hidden assignments with one loss of each type. It checks the branch probability and the normalized conditional state against the binomial likelihood formula.

The larger examples fix $`\theta=0.713`$ and condition on $`n/15`$ losses of charge 3 and $`n/3`$ losses of charge 0. The prior is uniform over integer types satisfying $`|k-n/3|\le n^{2/3}`$. For the mode $`k_e`$ the assigned clock weight is

```math
j=M/2+3(k-k_e)+r,\qquad r\in\{0,1,2\}.
```

The main state is invariant under $`\theta\mapsto\theta+2\pi/3`$. The exact three-component residue states for these two phases are orthogonal. The table reports squared overlaps with the clock target.

| Main calls | Pilot calls | Clocks | One sector | Finite pilot | Exact residue |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 60 | 16 | 1,216 | 0.32643650 | 0.76319701 | 0.97736706 |
| 240 | 32 | 4,352 | 0.33218400 | 0.86956473 | 0.99612627 |
| 960 | 62 | 16,352 | 0.33312259 | 0.93298098 | 0.99926274 |
| 3,840 | 124 | 63,424 | 0.33328521 | 0.96711849 | 0.99982909 |

**One sector** uses only $`r=0`$. **Finite pilot** uses the available unit gap between charges 0 and 1. This permits a simpler pilot than the general construction. It allocates $`\lceil\sqrt n\rceil`$ trials to each of Pauli $`X`$ and $`Y`$, with vacuum scored as zero. The verifier convolves the full outcome laws, takes the argument of the complex sum of the two scores, and assigns phase zero if both scores vanish. It averages the squared overlap over all pilot outcomes. **Exact residue** uses the true phase in the residue register as a benchmark. All three columns use the same $`M=16(n+2\lceil\sqrt n\rceil)`$, including the pilot budget.

The script checks the ordering and numerical ranges of these fidelities and their increase across these four cases. These are conditional diagnostics. They do not average over the main loss counts or establish monotonicity, uniform convergence or optimality.

## Sampling and delay

The second script enumerates every lost subset for a representative string of each weight, for all nontrivial loss counts through 13 probes. Exact fractions check 806 cases of the [fixed-count](../science/fixed-count.md) sampling law, variance, normalization and modular readout.

For [delayed memory](../science/memory.md), take 100 input and 100 output clocks at phases $`-0.08,0,0.08`$ radians. The script reconstructs the rephased target Gram matrix from the symmetric clock amplitudes and compares it with the cosine formula to absolute tolerance $`10^{-12}`$. It bounds the common record mass using the middle phase as reference. With quantum dimension at most two and any classical record, the product of this mass bound and the smallest Gram eigenvalue, divided by three, gives a lower bound on the worst trace error of approximately $`0.000614`$. This floating-point illustration is specific to the three phases. The proof uses a separate set of phases for each dimension.
