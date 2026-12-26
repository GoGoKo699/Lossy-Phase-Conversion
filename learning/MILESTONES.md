# Thirty milestones in lossy phase conversion

The first ten milestones assemble the operational meaning of a clock and a channel. The remaining twenty connect the two constructions, their limits and their storage requirements. Each question has a target and a reason for learning it. The [bridge](README.md) identifies the sections of Watrous used for the foundations. The research steps are given in the linked proofs.

## Background and preliminaries

### M01 · What carries the unknown phase?

Compare level populations and off-diagonal matrix elements of a clock. Locate the phase in coherence. A clock turns the unknown number into a physical input.

Starting point. Watrous §2.1.2 · [Model](../science/model.md)

### M02 · How does a surviving level transform?

Apply the diagonal survivor operator to a two-level superposition and compute its norm. The norm determines whether loss depends on the prepared state.

Builds on M01. Watrous §2.2.1 · [Model](../science/model.md)

### M03 · What does a vacuum flag reveal?

Add the erasure Kraus terms and distinguish a lost position from a lost level label. The readout must work without access to the lost system.

Builds on M02. Watrous §2.2.2 · [Model](../science/model.md)

### M04 · Why give the environment a register?

Represent one channel by an isometry followed by a partial trace. Explain which branch phases disappear. This freedom later shifts the charge needed by the processor.

Builds on M03. Watrous §2.1.3, 2.2.2 · [Programming](../science/programming.md)

### M05 · Why can a tiny phase change be visible?

Multiply clock overlaps and take the inverse-square-root phase scale. A single pair of phases will test large conversion rates.

Builds on M01. Watrous §3.1.1 · [Limits](../science/limits.md)

### M06 · What does a reference system test?

Contrast a probability check on basis strings with a diamond test on coherent joint inputs. One uniform guarantee must cover unknown data.

Builds on M04, M05. Watrous §3.3.1–3.3.2 · [Programming](../science/programming.md)

### M07 · How do many clocks encode a single integer?

Expand a tensor product in normalized equal-weight states and derive the binomial probabilities. The amplitude in each symmetric sector is a square root.

Builds on M01. Watrous §2.1.2 · [Extraction](../science/extraction.md)

### M08 · How can a measurement preserve useful coherence?

Subtract two counts reversibly and measure only the difference. Identify the surviving superposition. Loss information can be read without measuring the original weight.

Builds on M03, M07. Watrous §2.3.1 · [Extraction](../science/extraction.md)

### M09 · When are two weight distributions close enough?

Bound the overlap of aligned square-root amplitudes by summing the smaller mass in each cell. Total variation can control a trace distance after the phases match.

Builds on M05, M07. Watrous §3.2.1 · [Extraction](../science/extraction.md)

### M10 · What does a conversion protocol have to deliver?

Specify inputs, admissible ancillas, timing, target and error in each direction. Combining these distinctions explains why local sensitivity alone cannot settle the question.

Builds on M06, M08, M09. Watrous §3.3 · [Model](../science/model.md)

## Narrative and innovation

### M11 · Which pair determines the rate?

Turn the minimax radius into intersecting real intervals and find a touching pair. This links the worst input in programming to the optimal pair for extraction.

Builds on M10. Watrous §1.2.1 · [Model](../science/model.md)

### M12 · Why estimate the charge of the data?

Evaluate the mean and variance of the statistic built from lost positions and labels. The statistic lives in the dilation and can be used without measuring the data.

Builds on M04, M11. Watrous §1.2.2 · [Programming](../science/programming.md)

### M13 · How can unequal variances yield one clock law?

Compute the extra variance supplied only on losing a level. Check the residual has the same variance for each symbol. A single program must work independently of the data word.

Builds on M12. Watrous §1.2.2 · [Programming](../science/programming.md)

### M14 · Why smooth before rounding?

Explain why a weak Gaussian limit may miss whole integer residue classes. Use a Taylor remainder after smoothing. A uniform discrete probability bound makes the normalization stable in aggregate.

Builds on M13. Watrous §1.2.2 · [Programming](../science/programming.md)

### M15 · What makes the processor an isometry?

Normalize each column by its total probability and recover both input labels from the joint output labels. Orthogonality makes the operation valid on superpositions.

Builds on M04, M14. Watrous §2.2.2 · [Programming](../science/programming.md)

### M16 · How does the diamond estimate avoid a dimension penalty?

Group the dilation errors by clock weight. Show why error columns are orthogonal even with a reference. This closes the programming direction in the required norm.

Builds on M06, M09, M15. Watrous §3.3.2 · [Programming](../science/programming.md)

### M17 · Why use a wide band of excitation counts?

Compare the prior width with the square-root fluctuation scale and the full input range. A nearly flat local prior leaves the loss likelihood in control.

Builds on M07, M11. Watrous §1.2.2 · [Extraction](../science/extraction.md)

### M18 · Why is the conditional state pure?

Count completions of each surviving string for a fixed erasure assignment. Show the vectors agree for equal counts. Forgetting the hidden labels leaves a coherent packet.

Builds on M08, M17. Watrous §2.1.3 · [Extraction](../science/extraction.md)

### M19 · Where is the packet centered?

Form the ratio of adjacent conditional probabilities and bound the displacement of its mode. The mode provides a known shift even though the input weight stays hidden.

Builds on M18. Watrous §1.2.2 · [Extraction](../science/extraction.md)

### M20 · Why does the packet have the right width?

Use the log-ratio slope, the Gaussian tail bound and the optimal upper-level fraction to identify the variance. This matches the programming radius after accounting for the charge gap.

Builds on M11, M19. Watrous §1.2.2 · [Extraction](../science/extraction.md)

### M21 · What can the best pair miss?

Identify phases separated by a full cycle of that pair. Check the charges zero, one and three. An optimal local choice can fail to identify the global phase.

Builds on M11, M20. Watrous §3.1.1 · [Resources](../science/resources.md)

### M22 · Why is a small pilot enough?

Combine measured gap phases using integer coefficients. Bound the error on a register containing only the missing residues. Only a fixed number of phase powers must be estimated.

Builds on M21. Watrous §2.3.1 · [Extraction](../science/extraction.md)

### M23 · How are perfect clocks approached on every phase?

Relabel weights and residues, compare to the clock binomial and handle out-of-range weights with a physical fallback. The uniform trace bound includes all loss records and pilot outcomes.

Builds on M09, M20, M22. Watrous §3.2.1 · [Extraction](../science/extraction.md)

### M24 · Why can neither rate improve?

Compose the two conversions in opposite orders and apply the nearby-phase test. Trace-distance contraction forbids a fixed fractional increase in clock count.

Builds on M05, M16, M23. Watrous §3.1.1 · [Limits](../science/limits.md)

### M25 · How do two survival probabilities trade?

Divide their clock rates, track rounding and derive the three-to-one example in both directions. The intermediate clocks can wait for a new input.

Builds on M24. Watrous §3.3 · [Limits](../science/limits.md)

### M26 · What can a classical record preserve?

Find a common part of two record laws and test the two outputs against their ideal projectors. A classical record alone cannot drive a positive delayed rate.

Builds on M05, M25. Watrous §3.1.1 · [Limits](../science/limits.md)

### M27 · Why does a growing memory suffice?

Estimate a coarse phase, rotate the remaining clocks and truncate the number of residual excitations. A classical estimate can reduce quantum storage even though it cannot replace it.

Builds on M07, M26. Watrous §2.3.1 · [Memory](../science/memory.md)

### M28 · Why must the dimension diverge?

Compare more nearby targets than the memory dimension. Use a Gram lower bound on their common record. This closes the memory threshold even with unlimited classical storage.

Builds on M15, M26, M27. Watrous §1.1.3 · [Memory](../science/memory.md)

### M29 · What changes when exactly t sites vanish?

Derive the hypergeometric variance and use its local limit once for programming and once for extraction. The uniform subset law fixes the joint output guarantee and the range of loss counts.

Builds on M14, M20, M24. Watrous §1.2.2 · [Fixed count](../science/fixed-count.md)

### M30 · What can one bank of phase gates replace?

Give a conversion, a converse and the delayed storage requirement. State which loss models, ancillas and limits each needs. The rate, phase ambiguity, memory and fixed-count results now describe one physical task.

Builds on M25, M28, M29. Watrous §3.3 · [Scientific synthesis](../science/README.md)
