# Scientific and export checks

Apply the sections relevant to the actual figure. A formatting pass does not authorize redefining a metric or changing an analysis. Separate scientific questions from presentation fixes, and report which checks were possible.

## Data and metric meaning

- Verify the source arrays, coordinate system, shape, ordering, units, and correspondence between reference and prediction. For images, check origin, extent, transpose, masking, and physical aspect ratio. For curves, preserve coordinate/data pairing when sorting.
- Check nonfinite values, missing samples, invalid denominators, and samples outside the displayed domain. Record the count and reason for exclusions. A masked or missing value is not a zero.
- Verify that training, validation, and test labels match the data used. Identify the sampling unit: runs, subjects, simulations, fields, or individual observations. Correlated grid points do not automatically become independent replicates.
- State the exact error or score definition. For a relative norm, identify the denominator, weighting, integration domain, and handling of zero reference norm. Distinguish an absolute error, signed residual, pointwise relative error, and relative norm.
- Check whether a norm is discrete or approximates a physical integral, including any nonuniform-grid weights. Match the manuscript's definition rather than substituting a familiar one.
- Preserve aggregation order. Distinguish a mean of per-case errors from the error of a mean prediction, and a mean over runs from a mean over spatial locations. Identify which axis of an array each operation reduces.
- Distinguish percentages from fractions. Label 0.05 as a fraction or display 5 with a percent label; do not combine one convention's values with the other's label.
- Verify reported statistics against the current plotted sample selection. A value labeled R² is not automatically squared Pearson correlation. State whether metrics use original or transformed data; do not infer the definition from a title.

## Uncertainty and comparisons

- Specify the center statistic, spread or interval, level, calculation method, sampling unit, and sample size. Distinguish standard deviation, standard error, confidence interval, prediction interval, credible interval, and empirical quantiles.
- Distinguish ensemble or across-run variation from uncertainty over independent test cases. Do not convert one into the other by changing a label. For a band over a curve, state pointwise or simultaneous coverage when making a coverage claim.
- When aggregating positive errors in log space, state what was logged and how the center and bounds return to the plotted units. A geometric mean and a standard deviation in original units describe different aspects of a distribution. For a log-space spread, describe the corresponding multiplicative bounds on the original scale.
- Check array alignment and interval bounds. A mean need not lie within a central quantile interval; do not “repair” a valid interval merely to force it around the chosen center.
- If tests or significance annotations are requested, name the test, pairing or independence assumption, sample size, and any multiple-comparison treatment. Do not infer significance from visual separation or overlapping error bars.
- Use the same definitions, evaluation domain, and comparable axis/color scales across methods. Disclose differences in inputs, budgets, sample selections, or normalization that affect interpretation.
- For convergence, state what one step counts and whether the contributing case count changes over the curve. For runtime, identify the timed stage, units, hardware, and workload. Comparisons based on iteration counts alone establish step efficiency only when the steps are comparable.
- Make a theoretical reference, empirical fit, measurement, and model prediction visually distinguishable and correctly named. Do not draw a fitted trend as a theoretical guarantee.

## Axes, scales, and transformations

- Each axis identifies its quantity and unit, or explicitly dimensionless normalization. A label such as `r/r₀` requires the reference scale to be defined in the caption or manuscript.
- Use a unit-aware, dimensionless argument for an explicitly transformed label, for example `log₁₀(q/q₀)`, and define the reference quantity. If data remain in physical units on a log axis, keep the physical quantity label and show log-spaced ticks.
- Check all values and interval endpoints before applying a log scale. Do not silently take absolute values or add epsilon. Use a justified mask with counts, a different scale, or a scientifically defined detection limit, and disclose the choice.
- Identify scientific-notation multipliers and offset text. Avoid applying a scale factor once to the data and a second time through labeling.
- Check range truncation, saturation, broken axes, and restricted viewports. If extremes are outside the visible range, show or explicitly report them. Bars normally require a zero baseline; line plots do not always require one.
- For histograms, distinguish counts, probability per bin, density per unit of the variable, and density per unit of a transformed variable. Account for bin width when claiming normalization, particularly with unequal or logarithmic bins.
- For maps, distinguish log color normalization from already log-transformed values. Give the colorbar the matching ticks and label. Mark saturation and missing values; do not encode both as the same endpoint color.

## Labels, legends, and captions

- Match variable names, subscripts, superscripts, units, and method names to the manuscript. Define abbreviated labels in the caption. Do not place unresolved placeholders in a figure called final.
- Every curve, band, marker type, hatch, and color encoding has an unambiguous explanation. Check that legend handles match actual line styles, marker fills, and band colors.
- Remove duplicate entries only when they are semantically redundant. If identical labels conceal different conditions, name those conditions or add a second key.
- Keep legend order stable across panels and figures. Use shared legends only when the encoding truly is shared. Check that long dash samples are long enough to be recognized.
- Panel letters are unique, ordered, aligned, and referenced correctly in the caption. In the export, check that each letter sits on the title baseline above the plot and entirely to the left of the y tick text. Use the same title padding on panels without headings. Check for clipping or overlap with a neighboring panel. Keep panel headings short and specific to the condition or variable.
- A caption should state what is compared, panel roles, quantities and conditions, the meaning of visual encodings, uncertainty and sampling, and consequential processing. Define error metrics or refer to their established manuscript definition. Describe supported findings without inventing a conclusion.
- For a benchmark figure, name test conditions in panel order. Separate summaries across test cases from example predictions, and state each example's selection rule when available. Identify values held fixed in a parameter sweep when they affect the comparison.

## Export and visual inspection

- Set physical dimensions explicitly. Follow the user's or venue's requirements. If unknown, document the provisional size and avoid claiming venue compliance.
- Use vector output for text, axes, and ordinary linework. Dense fields or point collections can be rasterized inside a vector file. Confirm fonts and mathematical glyphs survive export; inspect embedding and font types when the submission rules require it.
- For raster output, determine pixels from final size: pixels = width in inches × dpi. A 3.5 in wide figure is 1050 pixels at 300 dpi and 2100 pixels at 600 dpi. These are arithmetic examples, not universal journal thresholds. A 300 dpi preview and 600 dpi raster line-art export are practical starting points when no specification is supplied.
- High dpi cannot repair tiny text or low-resolution source data. Never substitute a screenshot of a notebook for a generated figure.
- Inspect the saved PNG and the rendered vector export, not only the interactive canvas. Check page dimensions after tight bounding-box cropping; fit-to-width placement can change the effective font size. Use layout adjustments or fixed page bounds when exact dimensions matter.
- Inspect every panel for clipping, overlaps, missing glyphs, illegible scientific-notation offsets, misleading color limits, crowded ticks, legend/data collisions, and unreadable line or marker distinctions. Check both zoomed detail and the intended physical size.
- Check essential comparisons in grayscale and with an appropriate color-vision simulation when available. If simulation is unavailable, retain redundant encodings and disclose the unperformed check rather than claiming accessibility was verified.
- Regenerate from a clean execution state when execution is available. Record the command, input references at the permitted confidentiality level, relevant plotting-library versions, and any random seed. Do not include credentials or private source code in a shared manifest.
- Report evidence accurately: distinguish “rendered and visually checked,” “data and metrics checked,” and “code prepared but not run.” Unresolved units, metric definitions, or uncertainty semantics block a claim of submission readiness.
