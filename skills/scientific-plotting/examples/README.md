# Scientific plotting examples

Three reproducible examples use only synthetic data generated within the script. The curves and map values are for demonstration. All axis labels, legends, and captions describe the quantities actually plotted.

## Regenerate the figures

Run from the toolkit root with NumPy and Matplotlib installed.

```bash
python skills/scientific-plotting/examples/generate_figures.py
```

The script writes a PDF and a 300 dpi PNG for each figure to the `figures/` directory next to the script. Pass `--output-dir /path/to/output` to choose a different directory. Tested with NumPy 1.23.2 and Matplotlib 3.8.3. The figure dimensions are illustrative manuscript placements.

## Grid convergence · 89 × 78 mm

![Log-log convergence curves for centered and forward finite differences](figures/grid-convergence.png)

**Caption.** Relative discrete ℓ₂ error of forward and centered finite differences for derivatives of 40 synthetic functions of the form exp(ax), with independent uniform draws of a between 0.7 and 2.3. Both schemes are evaluated at the same interior grid points on the dimensionless interval [0, 1]. Error is the ℓ₂ norm of the derivative error divided by the ℓ₂ norm of the analytic derivative for each function. Markers show medians and the shading spans the 16th–84th percentiles across the 40 functions at each grid spacing. Seed 1729.

[PDF](figures/grid-convergence.pdf) · [PNG](figures/grid-convergence.png)

## Reference, prediction, and absolute error · 180 × 79 mm

![Three concentration maps with a shared concentration scale and a separate absolute error scale](figures/field-comparison.png)

**Caption.** Synthetic concentration on a 1.2 m square domain. The reference (A) and prescribed prediction (B) share one color scale. The absolute difference (C) has its own scale in the same physical units. The prediction is constructed by shifting, broadening, and reducing the amplitude of the primary plume. Both fields are sampled on identical 160 × 160 uniform cell centers. Each cell's value is displayed without interpolation between cells.

[PDF](figures/field-comparison.pdf) · [PNG](figures/field-comparison.png)

## Pressure profile and ratio · 89 × 102 mm

![Log-scaled pressure profile and a shared-x panel showing prediction divided by reference](figures/profile-ratio.png)

**Caption.** (A) Analytic synthetic pressure reference and the arithmetic mean of 40 synthetic pressure profiles. The shading spans the pointwise 16th–84th percentiles across profiles. Each profile uses an independent draw of an amplitude adjustment and a radial tilt. (B) Mean and percentile bounds divided by the positive reference pressure at each radius. The dashed line marks unity. Seed 1730.

[PDF](figures/profile-ratio.pdf) · [PNG](figures/profile-ratio.png)
