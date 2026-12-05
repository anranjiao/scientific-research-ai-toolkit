# Author style reference

These provisional preferences are based on public examples of the author's scientific exposition and the requested writing style. They are not an attempt to reproduce published text. Author-selected local drafts and corrections take priority.

## Reference papers

- Jiao et al., *One-shot learning for solution operators of partial differential equations*, Nature Communications 16, 8386 (2025). https://doi.org/10.1038/s41467-025-63076-z
  - Style observation from the abstract, introduction, results setup, and methods: establish the limitations of existing solution strategies, define the learning problem, explain the local-to-global mechanism, and introduce the necessary conditions and notation before discussing examples.
- Jiao et al., *Solving forward and inverse partial differential equation problems on unknown manifolds via physics-informed neural operators*, SIAM Journal on Scientific Computing 48(1), C136–C163 (2026). https://doi.org/10.1137/24M1675254 ; preprint https://arxiv.org/abs/2407.05477
  - Style observation from the accessible preprint abstract: distinguish the meaning of an unknown manifold, the numerical differentiation mechanism, the theoretical analysis, the forward experiments, and the Bayesian inverse problem. Qualify empirical findings by the settings in which they are observed.

## How to apply the style

- Start with the actual mathematical or physical question, not a fashionable method name.
- Introduce a method through its operational mechanism: what is learned, how it is computed, and how its outputs are used.
- Connect equations to prose: define the mathematical object, specify its inputs and outputs, and explain why the particular relationship is needed. Avoid paraphrasing every symbol mechanically.
- Separate numerical approximation, physical constraints, learning, and downstream inference when they play different roles.
- Use stable field-specific terminology and evidence-first comparisons. Preserve qualifications such as "for the tested cases" or "when the number of observations is small."
- Prefer the author's own approved sentences to these general observations. If a published example contains wording the author now dislikes, follow the current preference.

## Local reference material

For a new draft or a substantial rewrite, inspect the relevant section of one or two local reference papers under `personal/` when available. Do not read every paper for a one-sentence polish. See `personal/README.md` for suggestions on what to add. Never borrow a paper's results or copy distinctive wording into a new manuscript.
