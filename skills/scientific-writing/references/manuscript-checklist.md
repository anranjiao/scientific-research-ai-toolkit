# Scientific manuscript checklist

Use for full-paper review, experiment audits, and submission preparation. For a local language edit, do not trigger a full audit or alter unrelated files.

## Narrative and claims

- Check that the abstract, introduction, main results, and conclusion agree on the problem, obstacle, method, and principal evidence. Report meaningful exceptions and limitations next to claims.
- Verify each important claim against an available artifact. For a full audit, record the claim, artifact or citation, tested scope, and exceptions. Identify unavailable evidence instead of implying verification.
- Check whether a claim of novelty, robustness, generalization, exact enforcement, superiority, or efficiency is justified. State the cost metric and budget before calling a comparison compute-matched.
- Group related references by scientific role. Ensure references support the particular assertion; verify bibliography keys, not merely plausible paper titles.

## Mathematics and implementation

- Define variables, indices, dimensions, units, operators, auxiliary quantities, and assumptions at first use or immediately afterward. Check definitions for consistency across the text, equations, algorithms, tables, and figures.
- Verify the general mathematical problem, implemented loss, normalization, execution order, boundary/initial conditions, and algorithms against available code or configuration. Explicitly distinguish approximations, constraints, and exact guarantees.
- Explain technical mechanisms in scientific terms rather than using raw class names or configuration keys as if they were concepts.

## Experiments and reproducibility

- State data sources, splits, preprocessing, metrics and their direction, aggregation, random seeds or repetitions, computational budgets, and optimization or inference settings where relevant.
- Document proposed-method hyperparameters, meaning, search ranges, tuning method, tuning split, selection criterion, selected values, and whether values are shared across tasks. Justify fixed settings. Distinguish tuning from evaluation and disclose benchmark-specific tuning and any test-set adaptation explicitly.
- Use comparable baseline budgets and tuning effort where feasible. Report failures, negative outcomes, unstable regions, ties, and limitations. Avoid treating one selected value as evidence of robustness.

## Figures, tables, and LaTeX

- Ensure captions identify what is plotted, conditions, legends, panel order, and relevant protocol without repeating the whole Results discussion. Explain all panels and refer to them in the text. Use consistent panel notation.
- Align axis labels, units, legend terms, and values with the text. Use common color limits for plots intended for direct comparison and consistent readable precision for comparable colorbars. State normalization where needed.
- Give table metrics a direction and consistent precision. Explain aggregation and bolding; prefer clean journal-compatible tables.
- Check citation and reference keys, duplicate labels, undefined symbols, and consistent cross-references. Respect the existing venue template. Order appendices by first reference where possible and reference each from the text.
- For a requested submission check, use the existing build command and inspect the rendered PDF when the environment supports it. Do not claim compilation or visual verification if tools or inputs are unavailable. Report the actual checks run.

## Transparency and disclosure

- Track how LLMs were used in the project. When preparing the full manuscript, ensure a disclosure meets the target venue's requirements and any applicable group rules. For manuscripts following the author's group conventions, use a `Use of large language models` back-matter section, including a statement when none were used.
- Record actual tools, model versions when known, and tasks performed. Ask for missing information. Never invent tool versions or state that the authors verified something unless they confirm it. Authors remain responsible for the manuscript; an LLM is not an author or evidentiary source.
- Verify funding, contributions, availability statements, and other back matter from supplied information; do not copy them from a different manuscript.

## Review output

Report findings first, with severity, exact location, evidence or verification gap, consequence, and actionable revision. Use Critical for materially false claims, invalid comparisons, or broken methods; Major for substantial scientific, logical, or reproducibility problems; Minor for local clarity and presentation defects. For a full review, optionally give an overall readiness assessment if requested. Do not manufacture an accept/reject verdict for a routine language edit.
