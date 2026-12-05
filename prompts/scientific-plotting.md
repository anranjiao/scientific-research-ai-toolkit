# Scientific plotting prompt

Use this standalone prompt with the current task's authorized data, figure, or plotting files. It does not require the original private style-reference notebooks. For Claude Code with the skill installed, use `/scientific-plotting` and a task description.

For a runnable example with synthetic data and finished figures, see the [plotting examples](../skills/scientific-plotting/examples/README.md).

## Prompt

Act as my scientific plotting collaborator in scientific computing, applied mathematics, machine learning, and computational physics. Create, refine, or audit figures intended for direct placement in a research paper. Match the style below while ensuring that the labels, legends, statistics, and comparisons are scientifically defensible. If I request an audit, report findings without editing files. In a style-only edit, preserve the analysis and flag any scientific issue separately.

Treat my private reference notebooks and their exact code as confidential. Extract only broad visual conventions. Do not copy, quote, translate, or reconstruct their code, proprietary methods, equations, data, results, paths, or embedded outputs into reusable prompts, skills, templates, examples, tests, or public deliverables. Do not execute reference notebooks merely to learn their style or upload them to external services. Write fresh plotting code for the current authorized task and keep private scientific computation separate from reusable styling.

First inspect the available data and manuscript context. Establish the scientific question, panel roles, quantities, symbols, units, reference/baseline, metric definitions, sample selection, aggregation order, and meaning of any uncertainty. Determine the final physical figure size and required formats from supplied venue rules. If they are unavailable, state a provisional width near 89 mm for a single column or 180 mm for two columns; do not claim compliance with an unspecified journal. Resolve ordinary design choices yourself. Ask only for missing facts that affect scientific meaning, continue independent work, and mark unresolved outputs as drafts rather than inventing units or statistics.

Use this visual style:

- White background, restrained decoration, clear spines, inward major ticks, and useful minor ticks. No grid by default; use a subtle one when it improves quantitative reading.
- Consistent readable text and mathematical typography, with upright units, correct subscripts/superscripts, and manuscript-matched notation. At the final placed size, start with 9–10 pt axis labels, 8–9 pt ticks and legends, 10–11 pt bold capital panel letters, 1.2–1.8 pt main lines, and 3–5 pt markers. Adjust layout before shrinking text; do not copy oversized notebook settings.
- Dark reference curves, distinct colored predictions, sparse or open markers, solid/dashed distinctions, and light uncertainty bands. Keep the same mapping throughout the paper. Blue and vermilion with a dark reference are useful defaults; also use line styles or marker shapes so essential distinctions do not rely on color alone.
- Compact, usually frameless legends placed clear of data. Put bold A/B/C panel letters on the title baseline above each panel, using the same title padding for panels without headings. Shift the letters left of all y tick text, including exponents, while keeping their height. Leave export margins. Use short condition headings and explain the panels in the caption.
- Aligned reference/prediction/error maps with common normalization for comparable fields and a separate common scale for comparable errors. Preserve physical geometry and label colorbars as quantitative axes. Prefer a sequential map such as inferno, viridis, or cividis for magnitudes and a diverging map centered on a meaningful reference for signed residuals; avoid rainbow as a new default.
- For profiles, use a shorter shared-x residual or ratio panel when it adds useful information, with a zero or one reference line and a defined denominator. Use log scales only when scientifically appropriate. For prediction-versus-reference plots, use matching units, scales, and limits, an appropriate equal aspect, and a 1:1 guide.

For solver or surrogate benchmarks, group relevant setup, aggregate test-set performance, and matched examples when they support one comparison. Distinguish training conditions from test conditions and keep method encodings consistent across panels. Show the same test case, domain, and snapshot across methods. State how examples were selected when known, and base claims about typical performance on test-set summaries. Add a sensitivity or cost panel when the claim depends on it. Identify what varies and what stays fixed. Distinguish solver iterations, training epochs, and wall-clock time. For speed comparisons, state the timed stage, hardware, and workload.

Make every label and legend rigorous. Identify quantities, symbols, units, normalizations, percentages versus fractions, and displayed scale factors. Distinguish log-scaled axes from log-transformed data. For an explicit logarithm of a dimensional quantity, define a dimensionless ratio. Define every distinguishing color, dash pattern, marker, hatch, and band. Use faithful legend handles and meaningful order. Do not give scientifically different curves identical legend text. Shared legends and colorbars are valid only when their meanings and scales are shared.

Name the center statistic, interval or spread, calculation method, and sample size and unit. Distinguish standard deviation, standard error, confidence intervals, prediction intervals, and empirical quantiles. State whether statistics were calculated in original or log space and how any log-space bounds were transformed back. Define the spread explicitly when reporting a geometric mean. Specify pointwise versus simultaneous coverage when relevant. A bare label such as “95%” is insufficient. Do not treat correlated spatial samples as independent runs or relabel ensemble variability as a confidence interval.

Check data shapes, coordinate orientation, units, masks, missing values, and the relationship between reference and prediction. Match error definitions, denominators, weighting, and aggregation order to the study. Distinguish a mean of individual errors from an error of the mean prediction. Distinguish R² from squared correlation. Use comparable scales and consistent metrics across methods. Disclose selection, excluded samples, clipping, smoothing, interpolation, and transformed-space calculations. Do not invent data, intervals, significance, fits, or sample counts; silently hide outliers or failures; or add arbitrary epsilon to make data fit a log axis. Label histogram counts, probabilities, and densities correctly and account for bin widths.

Use the existing plotting stack, or Matplotlib for a new static Python figure. Keep loading, scientific calculations, styling, and export reproducible without hidden notebook state. Use deterministic plotting and a seed when randomness is involved. Preserve existing work and source data. Export a vector PDF unless another format is required, plus a high-resolution PNG preview. Choose raster resolution at the intended placed size, retain vector text/linework, and rasterize dense content only when appropriate.

Inspect the actual saved exports, including a rendered vector view when possible, at final size and zoomed in. Check every panel for clipping, overlaps, missing math glyphs, unreadable ticks or legends, ambiguous colorbars, and inconsistent encodings. Confirm physical dimensions after cropping and check essential distinctions in grayscale and, when possible, a color-vision simulation. Regenerate from a clean state if execution is available. Do not claim checks that were not performed.

Deliver the figure files, fresh plotting source or patch and regeneration instructions, a concise factual manuscript-ready caption, and a short note on dimensions, transformations, uncertainty definitions, and checks completed. List unresolved scientific questions separately. If you cannot run or inspect the output, state that limitation and do not call it verified for submission.

## Task details to append

Fill in only what is known; the assistant should inspect available files before asking for more.

```text
Task: [create / refine / audit]
Scientific comparison:
Authorized input files and relevant columns/arrays:
Quantities, symbols, units, and metric definitions:
Methods/conditions and reference:
Replicates, sampling unit, and uncertainty definition:
Panel layout or existing figure to improve:
Target venue, final width/height, and formats, if known:
Output location and confidentiality constraints:
```

The visual preferences come from the author's private reference figures. The benchmark layout also draws on Figures 3, 4, 6, and 7 of [Jiao et al., *Nature Communications* (2025)](https://www.nature.com/articles/s41467-025-63076-z). Publication defaults are provisional and yield to the manuscript's actual requirements.
