# Physical resources and delayed use

## What the rate counts

A clock is a specified state with unit charge gap. Three clocks per call at survival $`3/4`$ is the limiting exchange rate for large batches. It gives no exact single-trial transformation or access to three noiseless gates. The information comes from a coherent phase difference across a range of excitation numbers. All calls see the same phase.

| Component | Resources used |
| --- | --- |
| Main probe | A superposition of symmetric states on two levels of each of $`n`$ inputs, plus $`\lceil\log_2(n+1)\rceil`$ protected tag qubits during the calls |
| Global phase pilot | At most $`\sqrt N`$ of the $`N`$ calls in the general construction, two quadratures per chosen gap and one fixed-size residue register |
| Extraction | Flag measurements, coherent weight subtraction, a change of basis on the symmetric subspace, classical loss counts and preparation of the requested $`M`$ output qubits |
| Programming | A symmetric clock register with $`M+1`$ weights, the full data batch and a known isometry with a loss record and an integer shift |
| Fixed count | A tag of $`t+1`$ levels suffices and the pilot is unnecessary. The clock count may be superlinear in $`N`$ when the loss fraction tends to zero. |

An ideal clock batch can be retained in $`\lceil\log_2(M+1)\rceil`$ qubits using the Dicke basis. Extend this compression to a channel by replacing the orthogonal complement with a fixed state. Contractivity controls the effect of an imperfect extracted batch.

The proofs specify amplitudes by finite probabilities and Gaussian cell integrals of known parameters. An isometry on a finite subspace can be completed to a unitary with extra clean workspace. One preparation route is to factor a discrete probability distribution into conditional probabilities along a binary tree, rotate each next qubit conditioned on its prefix, and then apply the required phases. This may take exponentially many controlled rotations. The comparison Gaussian requires no infinite physical register. For fixed dimension and fixed partial survival the programmed output, record and clock registers together require only linearly many qubits, counting the data. Precomputed coefficients and general joint processing can be expensive. No random-access data oracle, elementary gate bound or efficient implementation is assumed.

## A three-level example

Use charges $`(0,1,3)`$ and survival probabilities $`(1/2,1/5,4/5)`$. The radii per unit scale are $`(1,2,1/2)`$. The outer charges give $`3/(1+1/2)=2`$, greater than the two other pair scores $`1/3`$ and $`2/(2+1/2)`$. Hence $`C=4`$, $`R=16`$, and the upper level occupies about one third of the main probe. The large rate reflects both the gap of three and the chosen unit gap of the clocks.

Those two charges alone produce identical channels at phases $`\theta`$ and $`\theta+2\pi/3`$. This ambiguity survives infinitely many calls on that pair. A unit-gap pilot resolves it. With the residue register, each weight packet produces consecutive clock weights. The [finite checks](../verification/README.md) show the overlap with and without the extra residues.

More generally, if the gcd of the charge differences were $`g_0\gt1`$, the entire supplied channel would repeat at $`2\pi/g_0`$. One unit-gap clock already separates those phases with nonzero trace distance. Even one such clock could not then be extracted uniformly with vanishing error. The [programming direction](programming.md) still works.

## The erasure memory is internal

In the simulation the processor creates the loss record from a known isometry. In extraction the only measured loss information is the physical pattern and the difference between two excitation counts. Neither device gives an observer access to its environment. Saving a copy of the clock weight in the programmer would be harmful. At the same loss record and shift, different total charges require different clock weights. Recording that weight suppresses the off-diagonal term between them.

[Memory between stages](memory.md) · [Optimality](limits.md) · [Scientific guide](README.md)
