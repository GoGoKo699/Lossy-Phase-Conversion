# From lost particles to a quantum program

One use of a lossy phase gate may return only a vacuum flag. Yet a whole batch can preserve enough coherence to run a new batch, with the data supplied later. Two constructions explain why.

1. [Model and exchange rate](model.md) defines the device, normalization of the phase and the error for each direction. An interval intersection selects the two levels that fix the rate.
2. [Programming](programming.md) builds a single isometry that transfers a clock phase to arbitrary input data. The key check is that the data and program basis labels can be recovered from the joint output and environment.
3. [Extraction](extraction.md) turns a count of erased excitations into a conditional distribution over the original charge. It then turns that distribution into a pure clock state without measuring the original charge.
4. [Optimality and device conversion](limits.md) transfers the matching bounds to any pair of devices. Two close phases suffice for both converses.
5. [Memory during the delay](memory.md) asks how little of the intermediate record must remain quantum. A finite collection of nearby phases rules out every bounded quantum dimension.
6. [Fixed loss count](fixed-count.md) handles correlated flags drawn uniformly without replacement. It allows the loss or survival fraction to tend to zero.
7. [Physical resources and a three-level example](resources.md) explains the role of noiseless workspace, missing charge residues and the limits of the construction.

For a first pass, read the model, the example and the two-phase argument. For an audit, check the orthogonality of the error columns in programming and the behavior near the edges of the prior in extraction.

[Overview](../README.md) · [Learning](../learning/README.md) · [Attribution](../references/RELATED_WORK.md) · [Verification](../verification/README.md)
