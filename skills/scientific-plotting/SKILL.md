---
name: scientific-plotting
description: Create, refine, or audit publication-ready scientific figures from research data, especially in scientific computing, applied mathematics, machine learning, and computational physics. Use for paper plots, multipanel comparisons, field and error maps, convergence curves, profiles, uncertainty bands, and rigorous axes, legends, colorbars, captions, and exports. Not for decorative illustrations or interactive dashboards.
---

# Personal Scientific Plotting

Produce figures that can be placed in a scientific manuscript at their intended size: clear quantitative comparisons, consistent visual encoding, precise mathematical labels, and reproducible exports. Match the author's established appearance while correcting ambiguity or misleading presentation in older examples.

## Scope and confidentiality

- Infer whether the task is to **create**, **refine**, or **audit** a figure. In an audit, report findings without editing files unless requested. In a style-only edit, preserve the data, statistics, masks, normalization, and scientific meaning; flag problems that require analytical changes.
- Treat private reference notebooks and their source code as confidential. Learn only general visual conventions. Do not copy, quote, translate, or closely reconstruct their code in this skill, reusable prompts, examples, templates, tests, or public deliverables. Do not include private data, results, equations, identifiers, paths, notebook outputs, or encoded notebook content in reusable materials.
- Inspect saved figure outputs and narrowly scoped style settings when available. Do not execute research notebooks merely to learn their appearance. Write fresh plotting code for the current task using ordinary plotting APIs; keep proprietary computation separate from reusable styling. Use current project data and code only within the user's authorized task and destination.
- This skill is self-contained. It does not require access to the original notebooks. Do not search for them or upload private inputs to external services. A style reference is not evidence for a new scientific result.

## 1. Establish the scientific figure specification

Inspect the supplied data, manuscript notation, existing figure, and project conventions. Before plotting, determine the following from available evidence:

- The scientific comparison, panel roles, independent and dependent quantities, units, and relevant domain.
- For a composite results figure, decide what the full test set establishes and what a selected example illustrates. Identify the training and test configurations, baseline, and any differences in evaluation or computational budget that affect the comparison.
- What each row, column, curve, marker, band, and color represents; the reference or baseline; and the intended audience.
- Metric definitions, preprocessing, sample selection, aggregation order, uncertainty meaning, and the independent sampling unit where applicable.
- Target physical width and height, manuscript font conventions, and required output formats. Follow supplied venue rules; consult current official rules if claiming compliance with a named venue.

Resolve ordinary layout choices autonomously. Ask only for missing information that changes scientific meaning or is necessary to finish the requested figure. Continue independent styling work while waiting. Never guess units, uncertainty definitions, or experimental conditions. If such information remains unresolved, label the result a draft and list the missing facts.

## 2. Apply the personal style

Read [visual style](references/visual-style.md) when creating or restyling a figure. It distinguishes observed preferences from improved publication defaults and gives final-size dimensions and chart-specific patterns.

Consult the [synthetic examples](examples/README.md) when you need a runnable reference for a convergence curve, a field comparison, or a profile with a ratio panel.

Use a white background, restrained decoration, clear spines and inward ticks, legible mathematical typography, and compact legends. Put bold panel letters on the title baseline above each panel and to the left of the full y tick labels. Use that same height above the plot on panels without titles. Keep colors and secondary encodings consistent across the paper. Prefer an uncluttered reference/prediction/error arrangement for field comparisons and a shared-x residual or ratio panel when it answers a useful question.

Design at the intended printed size. Do not reuse large notebook canvas sizes or font sizes blindly. Preserve data aspect ratios where geometry matters. Adjust layout before shrinking text. Use the project's plotting stack; for new static Python figures, Matplotlib is a practical default. Keep style changes local to the figure or a scoped style context.

For a solver or surrogate benchmark, group setup, aggregate results, and a matched example when they support the same claim. Keep method encodings consistent from convergence curves to example fields. Add a sensitivity or cost panel when it answers the figure's question. Label epochs, solver iterations, and elapsed time distinctly, and support speed claims with comparable timing measurements.

## 3. Make every encoding scientifically explicit

**Axes and notation.** Name the quantity and give its symbol and unit where useful, matching the manuscript. Distinguish dimensional quantities, normalized quantities, fractions, percentages, and transformed values. A logarithmic axis does not by itself mean the plotted data are `log10` values. Make scientific-notation multipliers visible and unambiguous. Define acronyms and specialized symbols in the caption.

**Legends.** Build entries from the actual plotted artists or faithful representative handles. Every encoding that distinguishes a scientific condition must be explained. If color identifies a method and dash style identifies a setting, explain both, using separate compact keys when clearer. Do not leave identical legend text on scientifically different curves. Order entries consistently with panel order or scientific meaning. Keep entries readable and clear of data and uncertainty bands.

**Uncertainty.** Name the center statistic, bounds, sampling unit, and sample size. For example, describe a median paired with the 16th–84th percentiles across test cases, or a 95% confidence interval computed by a stated method. Specify whether the center and bounds come from original or log space, including any back-transformation. A bare “mean ± SD” is ambiguous when the mean is geometric. Distinguish pointwise from simultaneous intervals when relevant. Do not infer the meaning of a supplied band from its shape or relabel variability as confidence.

**Colorbars.** Treat a colorbar as a quantitative axis: quantity, unit, scale or transform, sensible ticks, and any clipping must be identifiable. Use common color normalization for comparable reference and prediction maps. Use a separate scale for errors and share that scale across comparable error panels. Distinguish absolute, signed, and relative errors. Mark missing or masked regions distinctly from valid zeros.

Read the applicable sections of [scientific and export checks](references/figure-checklist.md) before declaring a figure finished. In an audit, use the checklist to prioritize scientific misrepresentation and ambiguous labels before cosmetic issues.

## 4. Preserve the evidence and make the result reproducible

- Verify array shapes, coordinate order, units, masks, and finite values. Check that labels, legends, and plotted data agree. Recompute reported summaries from authorized inputs when feasible; otherwise state what was supplied and unverified.
- Record transformations and their order. Averaging per-case relative errors differs from taking the relative error of an averaged field. Computing a mean in log space differs from plotting an arithmetic mean on log axes.
- Do not invent observations, confidence bands, fit results, significance, or sample counts. Do not silently smooth, interpolate, remove outliers, hide failed runs, clip ranges, or replace nonpositive log-scale values with an arbitrary floor. Disclose justified processing and excluded observations.
- Use deterministic plotting and a seed when randomness is actually used. Separate loading, scientific calculation, styling, and export sufficiently to reproduce the figure without hidden notebook state. Prefer a small script or existing project function over a new plotting framework.
- Keep the user's existing changes. Do not overwrite source data or unrelated figures. Do not bundle confidential dependencies or publish artifacts without authorization.

## 5. Export, inspect, and deliver

Export a vector PDF for manuscript placement unless the user or venue specifies otherwise, plus a high-resolution PNG preview. Offer SVG, EPS, or TIFF only when useful or required. Preserve vector text and linework; rasterize dense fields or large point clouds selectively when appropriate. Choose raster resolution for the final placed size, not the notebook display.

Open the actual exported files, including a rendered view of the vector file when possible. Inspect each panel at final physical size and in a zoomed view. Check the outer edges, panel letters, labels, math glyphs, legend handles, colorbars, and layout. Verify that export cropping has not changed the intended dimensions or cut off artists. Check grayscale distinguishability and color accessibility for the essential comparisons.

Return the figure files, the fresh plotting source or patch needed to regenerate them, and a concise manuscript-ready caption based only on established facts. Include a short note with data provenance at the appropriate confidentiality level, transformations, uncertainty definition, dimensions, formats, and checks actually performed. Put unresolved scientific questions separately. If the environment cannot execute or inspect an export, say so and do not claim that it is fully verified or ready for submission.
