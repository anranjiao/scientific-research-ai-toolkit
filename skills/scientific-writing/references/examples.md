# Scientific prose examples

These examples are illustrative and newly written. They are not quotations from published work, verified empirical results, or templates to copy mechanically. Retain technical terms when they are necessary.

## Replace abstraction with mechanism

**Before:** The incorporation of crystallographic symmetry facilitates the identification of physically consistent constitutive relationships by enabling a structured representation of inter-system interactions.

**After:** We use crystallographic symmetry to group interactions between slip systems and constrain the form of the constitutive laws.

Why: explain the operation, not its abstract significance.

## Remove artificial contrast

**Before:** Rather than merely optimizing predictive accuracy, our framework embraces a holistic perspective that incorporates physical consistency.

**After:** We evaluate candidate equations based on both prediction error and physical consistency.

Why: state the criteria without portraying an unspecified alternative as inferior.

## Restore the verb

**Before:** The implementation of an additional residual penalty leads to a reduction in the prediction error.

**After:** Adding a residual penalty reduces the prediction error.

Why: move the action into a verb. Keep the claim only if the evidence supports it.

## Scope claims to the evidence

**Before:** The results demonstrate the remarkable robustness and superior generalization of the proposed method.

**After:** The method achieves a lower relative error than the baseline in eight of the ten test cases.

Why: a concrete, conditional observation is more informative than a broad claim. The count is hypothetical and must be replaced with actual evidence in a manuscript.

## Preserve mathematical meaning

**Before:** We leverage the powerful equivariance property inherent in the learned system to obtain a more physically meaningful mapping.

**After:** We require the mapping to be equivariant under the prescribed permutations of the slip systems.

Why: identify the precise constraint. If the method only penalizes symmetry violations, do not describe it as enforcing exact equivariance.

## Avoid repetition without losing information

**Before:** The governing law describes the evolution of the density. This density evolution is governed by a constitutive equation that determines how the density changes over time.

**After:** The constitutive equation governs the evolution of the density.

Why: remove the second statement when it adds no new information.

## Keep useful technical detail

**Before:** The operator is evaluated on each local domain, and the local predictions are coupled by an iterative solver subject to the boundary conditions.

**After:** No change needed.

Why: the sentence already specifies the operation, coupling, and conditions. Replacing every phrase is not an improvement.

## Preserve cautious interpretation

**Before:** The lower error proves that the model has discovered the true underlying physical law.

**After:** The lower error indicates that the fitted law better predicts the observed data under the tested conditions. Additional evidence is needed to identify the underlying law uniquely.

Why: predictive accuracy does not establish unique physical identification.

## Use paragraphs to develop scientific reasoning

**Before:** A key challenge is the high-dimensional search space. To address this challenge, we introduce a symmetry-based approach. This approach provides a principled framework for reducing complexity. These results highlight the importance of symmetry.

**After:** The number of candidate interactions grows with the number of slip systems. Crystallographic symmetry identifies interactions that are physically equivalent. We therefore share the functional form and coefficients within each interaction class, reducing the number of distinct terms to discover.

Why: the revised paragraph explains how the scientific structure motivates the design. Verify the proposed constraints against the actual implementation.
