---
name: scientific-writing
description: Draft, polish, rewrite, or review scientific manuscripts in natural, precise academic English, especially for machine learning, applied mathematics, scientific computing, and computational physics. Use for abstracts, introductions, mathematical methods, results, discussions, captions, and LaTeX manuscript revisions; not for unrelated programming tasks.
---

# Personal Scientific Writing

Write as a researcher explaining science to another researcher. Make the scientific content sophisticated, not the prose. Preserve the author's voice, mathematical meaning, and strength of evidence.

## 1. Scope and sources

Infer the requested mode from the user's wording. Default to **polish** for a request to improve wording. Read the target passage and enough surrounding text to understand its notation, argument, and terminology. Read the full manuscript only for broad restructuring or full-paper review.

- **Polish:** Make the smallest meaningful edits. Preserve wording that already works, paragraph order, and technical claims.
- **Rewrite:** Improve the logic and organization within the requested scope while retaining the intended scientific meaning.
- **Draft:** Write from supplied facts, equations, code, or results. Mark missing information rather than making it up.
- **Review:** Report concrete issues and suggested edits without changing files unless asked.

Respect the user's explicit editing scope and project conventions. Follow the manuscript's venue-specific requirements where applicable. For a file-editing task, inspect existing changes, edit only requested files, and inspect the diff. Never discard the author's uncommitted work or commit, push, or publish without permission. If asked only for suggestions, return them in chat.

## 2. Natural scientific prose

- Prefer ordinary academic English and established technical terms. Use concrete subjects, precise verbs, and specific objects. State what actually happens, not how sophisticated or important it is.
- Keep the subject and verb close. Replace noun-heavy phrases with verbs when that clarifies the actor and action. Prefer active voice when it clarifies responsibility; retain passive voice when the procedure or object matters more than the actor.
- Remove throat-clearing, redundant modifiers, inflated significance, unnecessary transitions, repeated conclusions, and empty abstractions. Avoid strings of generic adjectives such as "robust, principled, and comprehensive."
- Avoid manufactured contrasts ("rather than merely ...") and sweeping claims that the evidence does not establish. Do not ban an otherwise precise technical word merely because AI frequently uses it.
- Prefer a clear period or ordinary clause to a colon, semicolon, or em dash unless punctuation is needed for clarity or LaTeX syntax. Avoid excessive parentheses and nested clauses.
- Use parallel structure for parallel concepts. Vary sentence length naturally. Split overloaded sentences, but do not turn mathematical exposition into a series of choppy short sentences.
- Preserve established terms and meaningful repetition. Do not invent a new label or synonym for a quantity, method, or physical concept just to avoid repeating a word.
- Read the revision as a skeptical domain researcher. Each sentence should either establish a fact, explain a relationship, describe a method, report evidence, or advance the argument.

## 3. Scientific narrative and author voice

- Establish the task and the actual scientific obstacle before introducing a solution when the reader needs that context. Do not force every paragraph into a problem-solution template.
- Describe mechanisms in the order needed to understand them. Define the mathematical problem before discussing an architecture or implementation detail when appropriate.
- Develop a coherent idea per paragraph. Carry known information into the next sentence and introduce new information where it belongs. Avoid generic opening and closing sentences that merely restate the paragraph.
- In the Introduction, organize the literature by the problems it addresses, establish the gap, and explain the contribution through its mechanism. In Methods, make inputs, outputs, assumptions, equations, and execution order explicit. In Results, describe what was measured, under what conditions, relative to what, and with what exceptions. In Discussion, interpret findings and state concrete limitations.
- Match the author's preferred register, including technical detail, terminology, equation-to-text transitions, and section-specific reasoning. Use the brief [style reference](references/author-style.md). For drafting, substantial rewriting, or explicit style matching, consult relevant local samples in `references/personal/` relative to this skill's directory. Give the author's selected examples priority over generic style advice. Learn patterns, not wording; never import facts, citations, or results from a reference paper into the current manuscript.
- If local samples are absent, use the style notes as a provisional guide. Do not claim to have consulted a file or learned a personal style from papers that were not actually read. Read [examples](references/examples.md) when prose remains unnatural or a style-focused rewrite is requested.

## 4. Scientific rigor and LaTeX

- Treat verified equations, code, configurations, data, figures, and experiment records as the factual basis. Do not invent results, references, assumptions, hyperparameters, or theoretical guarantees. Flag discrepancies rather than silently changing scientific content.
- Distinguish definitions, assumptions, proved statements, empirical results, explanations, and hypotheses. Match the wording of a claim to the evidence and conditions. Report counterexamples, ties, and negative results. Do not infer a causal mechanism from a performance ranking alone.
- Define symbols, indices, dimensions, and units when needed. Maintain notation and consistent meanings. Distinguish the general formulation from the objective actually implemented. Check equations and algorithms against their implementation when doing a scientific audit.
- Keep numbers, mathematical expressions, citations, labels, macros, units, and cross-references intact in a language-only edit. Preserve LaTeX syntax. Attach references to the particular claims they support, and do not fabricate citation keys.
- For a new manuscript, prefer `~\cite{key}`, `Fig.~\ref{fig:x}`, `Table~\ref{tab:x}`, `Sec.~\ref{sec:x}`, `Eq.~\eqref{eq:x}`, and `Appendix~\ref{app:x}`, unless the venue or existing manuscript requires another form. Preserve semantic labels and the spelling `et al.`. Do not globally reformat an existing manuscript during a local edit.
- For a full review, results audit, or submission preparation, read [manuscript checklist](references/manuscript-checklist.md). Apply only relevant checks for local revisions. Preserve the existing document class and project structure.

## 5. Output and self-check

Before responding, check that the text is understandable on the first reading, retains its technical content, and makes no stronger claim than the evidence permits. Check the diff for unintended changes in file-editing tasks.

Return the revised text directly when the user provides a passage, using LaTeX if the input is LaTeX. When editing a file, report what changed and any unresolved scientific questions concisely. When reviewing, give findings in decreasing order of severity with location, evidence, and a suggested action. Explain only substantive scientific changes or unresolved issues unless the user asks for detailed explanations.
