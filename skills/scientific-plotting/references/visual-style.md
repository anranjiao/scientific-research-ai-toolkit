# Visual style for scientific figures

## Basis and limits

This guide abstracts visual conventions from four private reference notebooks, including their saved figures and style settings. No notebook code, data, research results, images, or proprietary methods are included. The examples vary in polish; they establish a visual direction, not universal publication specifications.

Repeated features worth preserving:

- White backgrounds with little decoration, clear axes, inward ticks, and mathematical labels.
- Compact line plots using solid and dashed curves, occasional open markers, and light uncertainty bands.
- Black or dark reference curves contrasted with colored predictions; blue and red recur, but their roles vary between figures.
- Bold capital panel letters, aligned comparison grids, and short headings identifying methods or conditions.
- Reference, prediction, and error fields arranged for direct comparison, with narrow colorbars beside the corresponding groups.
- Logarithmic error and convergence plots, profile comparisons, and a main profile above a shorter ratio panel sharing the horizontal axis.

The guidelines below improve consistency, accessibility, and readability. The proposed sizes and palette are reusable starting points, not settings copied from the notebooks or requirements of any journal.

## Typography and physical dimensions

Choose the target width before tuning text. If the venue is unknown, use a provisional single-column width near **89 mm (3.5 in)** or a two-column width near **180 mm (7.1 in)**, state the assumption, and adapt when actual specifications are available. Let the scientific content determine height. Do not squeeze a many-panel comparison into one column.

Suggested sizes measured in the final placed figure:

| Element | Starting point | Decision rule |
|---|---|---|
| Axis labels | 9–10 pt | Legible without dominating the data |
| Tick, legend, and colorbar text | 8–9 pt | Avoid going below 7 pt; enlarge or simplify the layout first |
| Panel letters | 10–11 pt, bold | Use A, B, C consistently unless the manuscript uses another convention |
| Short panel headings | 9–10 pt | Identify the condition; move explanation into the caption |
| Main lines | 1.2–1.8 pt | Distinguish overlapping curves at final size |
| Reference lines | 0.9–1.3 pt | Visible, but subordinate to the measured comparison |
| Markers | 3–5 pt | Sparse enough not to hide trends or bands |
| Spines | 0.8–1.0 pt | Clear, consistent box or manuscript-matched frame |
| Major/minor ticks | About 3–4 / 1.5–2 pt long | Inward; minor ticks only when useful |
| Shaded bands | Alpha around 0.15–0.25 | Leave center curves and overlapping bands distinguishable |

Place each panel letter on the title baseline above its axes. Use the same vertical title padding on panels without headings. Shift each letter horizontally so its right edge is a few points to the left of the widest visible y tick label, including signs and exponents. Align letters at the same height within each row. Align stacked letters to the widest tick-label margin within their column. When an entire column omits y tick labels, keep a small gap before the left spine. Leave space at the figure edge so letters stay visible in the export.

Prefer a consistent, readable sans-serif text face and compatible mathematical typography; Computer Modern-style mathematics is consistent with the references. Follow manuscript or venue typography when specified. Do not mix unrelated fonts across panels. Use upright unit symbols and mathematical notation for variables, subscripts, and superscripts. Use actual TeX rendering only when needed and available; verify the exported glyphs either way.

Scaling a 12 pt label from a 7 in figure to 3.5 in makes it effectively 6 pt. Check the placed size, not just the source font setting. Large notebook canvases are not a shortcut to readable manuscript figures.

## Color and visual encoding

Set one mapping per figure family and retain it across the paper. A useful default is a dark reference curve, a blue primary prediction, and an orange or vermilion comparison. If existing manuscript colors already carry meaning, preserve that mapping.

An optional categorical starting palette is blue `#0072B2`, vermilion `#D55E00`, bluish green `#009E73`, purple `#CC79A7`, orange `#E69F00`, and dark gray `#333333`. This is a proposed palette, not a guarantee of accessibility: inspect the actual combinations, background, and final size. Add dash patterns, marker shapes, or direct labels so that essential distinctions do not depend on color alone.

Use a perceptually ordered sequential map such as `inferno`, `viridis`, or `cividis` for a nonnegative magnitude or error. `inferno` also matches one recurring field-map style in the references. Use a diverging map centered on a meaningful reference value for signed residuals, and a cyclic map only for a periodic quantity. Several older examples use rainbow maps; do not make that the default for new quantitative maps. Preserve one only for an explicitly requested faithful reproduction, with its limitations stated.

For two independent conditions, assign different channels deliberately, for example color for method and dash for regime. Explain both. Avoid a unique saturated color for every trajectory in a crowded plot; use small multiples, grouped summaries, or a few justified representative examples with selection disclosed.

## Layout patterns

### Solver and surrogate benchmark figures

Combine related panels when readers need them for one comparison. A compact sequence is setup, performance across test cases, and a matched example. Use a sweep or tradeoff panel if the claim depends on a parameter, mesh size, or computational cost. For several test regimes, use short column or row headings to identify the regime and reuse the same method colors, line styles, markers, and legend across panels.

- **Setup.** Show the relevant input field and its corresponding training solution or a small domain schematic. Label training and test inputs, outputs, and conditions explicitly. For a geometry transfer, identify the training domain and test domain and show what changed. Use the same case and coordinate frame across methods within each example group.
- **Test-set performance.** Plot convergence or final error for the defined test groups, identifying what varies and what is held fixed. Pair methods on the same test cases where possible. State the statistic, band construction, and sample count. A fixed baseline or target can be a thin labeled line when it helps interpret the results.
- **Example fields.** Place the input, reference, predictions, and error maps together when they explain where or why a method differs. Keep the scales comparable within each group. Identify the case, snapshot or slice, and selection rule in the caption when known. Call a hand-picked case illustrative and use the test-set results for claims about typical performance.
- **Sensitivity or cost.** Align accuracy and cost panels on the same parameter when showing the tradeoff. Distinguish number of points from mesh spacing, and wall-clock time per step from total training or inference time. Name timed stages, hardware, and workload when making speed comparisons.

The layout draws on Jiao et al. Figures 3 and 4 connect setup, convergence, and example predictions. Figure 6 pairs accuracy with timing, and Figure 7 separates evaluation on the original and changed geometries. Panel typography follows the author's conventions above. [Jiao et al., *Nature Communications* 16, 8386 (2025)](https://www.nature.com/articles/s41467-025-63076-z).

### Curves, convergence, and scaling

Use a compact rectangular panel, inward ticks, no background grid by default, and a frameless legend in unused space. A subtle major grid is appropriate when it helps quantitative reading. Use markers to identify measured settings rather than on every point of a dense curve. Open markers can keep close comparisons readable.

For a theoretical slope or scaling guide, use a restrained dashed line and an explicit label. Distinguish an expected order from a fitted order, and give the fitted range and uncertainty when claiming an empirical exponent. Use a logarithmic axis because of the data and question, not because it makes agreement look better.

### Profiles with residuals or ratios

Use a main panel above a shorter diagnostic panel, approximately a 3:1 height ratio, with aligned horizontal limits and one shared x label. Put the x tick labels on the bottom panel. Mark zero for a signed residual or one for a prediction/reference ratio. Define which ratio is shown and what happens when its denominator vanishes. Do not silently cut off excursions in the diagnostic panel.

### Reference, prediction, and error maps

Use rows or columns consistently for reference, predictions, and errors, and the other direction for methods, cases, or conditions. Align panel extents, coordinate orientation, and physical aspect ratios. Use short headings and group labels rather than repeating long titles in every panel.

Share normalization across maps of the same physical quantity being compared. Use one appropriately labeled colorbar per comparable group. Give errors their own common scale; an error scale may differ from the field scale, but should not silently differ by method. If independent scaling is necessary, make it explicit and avoid comparisons based on apparent intensity.

Do not stretch a physical domain merely to fill a rectangle. If interior tick labels are removed, retain enough outer labels, shared labels, or scale information to recover coordinates and units. Distinguish a masked domain from a low-valued field. Label the displayed interpolation or smoothing if it affects interpretation.

### Prediction versus reference

Use consistent units, matching axis scales and limits, and a 1:1 guide so departures are interpretable. Use equal aspect when comparing the same quantity on both axes. State whether metrics were computed in original or transformed space. For dense samples, use small transparent markers, hexagonal bins, or a density display with a labeled count/density colorbar. Do not join unrelated samples with a line.

### Distributions and grouped summaries

Choose histograms, violins, box plots, or points according to the sampling structure. Define count, probability, or density on the vertical axis; distinguish them. Use comparable bins or bandwidth choices across groups. Explain summary markers and intervals, give group sample sizes, and make group boundaries readable. Do not let a smoothed violin imply observations outside the valid support without explanation. Bars should start at zero unless a clearly marked exception is scientifically justified.

## Improvements to apply instead of copying exploratory artifacts

- Replace generic labels such as “value” or “units of y” with verified quantities and units.
- Replace bare “95%” bands with a precise interval description and sampling unit.
- Explain dash patterns even when colors already have legend entries; identical names must not hide a second experimental condition.
- Replace long run identifiers and metric dumps in titles with short headings and relevant caption details.
- Use compact scientific notation or meaningful group names instead of long unrounded numerical tick strings.
- Preserve outliers and failed cases, and disclose selections or range limits.
- Judge all labels, colorbars, and legend symbols at manuscript size, including the smallest panel in a composite.
