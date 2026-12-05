"""Generate three paper-style figures from self-contained synthetic examples."""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from matplotlib.ticker import LogFormatterMathtext, MaxNLocator
from matplotlib.transforms import offset_copy
import numpy as np


MM_PER_INCH = 25.4
BLUE = "#0072B2"
VERMILION = "#D55E00"
DARK = "#333333"
PAPER_STYLE = {
    "font.family": "DejaVu Sans",
    "mathtext.fontset": "cm",
    "font.size": 8.5,
    "axes.labelsize": 9.5,
    "axes.titlesize": 9.5,
    "axes.linewidth": 0.8,
    "xtick.direction": "in",
    "ytick.direction": "in",
    "xtick.major.size": 3.5,
    "ytick.major.size": 3.5,
    "xtick.minor.size": 1.8,
    "ytick.minor.size": 1.8,
    "legend.frameon": False,
    "legend.fontsize": 8,
    "legend.title_fontsize": 8,
    "legend.handlelength": 2.5,
    "figure.facecolor": "white",
    "savefig.facecolor": "white",
    "pdf.fonttype": 42,
}


def size_in_inches(width_mm, height_mm):
    return width_mm / MM_PER_INCH, height_mm / MM_PER_INCH


def add_panel_letters(fig, axes, letters, *, align_column=False):
    """Keep the title baseline while shifting letters left past the y ticks."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    tick_gutters = [
        max(
            (ax.bbox.x0 - label.get_window_extent(renderer).x0
             for label in ax.get_yticklabels() if label.get_text() and label.get_visible()),
            default=0,
        )
        for ax in axes
    ]
    for ax, letter, gutter in zip(axes, letters, tick_gutters):
        if align_column:
            gutter = max(tick_gutters)
        offset_pt = gutter * 72 / fig.dpi + 4
        title = ax.set_title(letter, loc="left", ha="right", fontsize=10.5, fontweight="bold")
        title.set_transform(
            offset_copy(title.get_transform(), fig=fig, x=-offset_pt, units="points")
        )


def convergence_data():
    """Relative derivative errors on the same interior points for both schemes."""
    rng = np.random.default_rng(1729)
    rates = rng.uniform(0.7, 2.3, size=(40, 1))
    intervals = 2 ** np.arange(8, 2, -1)
    forward_errors = []
    centered_errors = []

    for count in intervals:
        h = 1.0 / count
        x = np.linspace(0.0, 1.0, count + 1)
        values = np.exp(rates * x)
        exact = rates * values[:, 1:-1]
        forward = (values[:, 2:] - values[:, 1:-1]) / h
        centered = (values[:, 2:] - values[:, :-2]) / (2 * h)
        reference_norm = np.linalg.norm(exact, axis=1)
        forward_errors.append(np.linalg.norm(forward - exact, axis=1) / reference_norm)
        centered_errors.append(np.linalg.norm(centered - exact, axis=1) / reference_norm)

    return 1.0 / intervals, np.array(forward_errors), np.array(centered_errors)


def plot_convergence():
    h, forward_errors, centered_errors = convergence_data()
    fig, ax = plt.subplots(figsize=size_in_inches(89, 78), layout="constrained")

    for errors, label, color, linestyle, marker in (
        (forward_errors, "Forward difference", VERMILION, "--", "s"),
        (centered_errors, "Centered difference", BLUE, "-", "o"),
    ):
        lower, median, upper = np.quantile(errors, (0.16, 0.5, 0.84), axis=1)
        ax.fill_between(h, lower, upper, color=color, alpha=0.18, linewidth=0)
        ax.plot(
            h, median, label=label, color=color, linestyle=linestyle, marker=marker,
            linewidth=1.5, markersize=4, markerfacecolor="white",
        )

    ax.set_xscale("log", base=2)
    ax.set_xticks(h[[0, 2, 4, 5]])
    ax.xaxis.set_major_formatter(LogFormatterMathtext(base=2))
    ax.set_yscale("log")
    ax.set_xlabel(r"Grid spacing, $h$")
    ax.set_ylabel(r"Relative $\ell_2$ error")
    ax.legend(loc="lower right", title="Median and 16th–84th percentiles")
    return fig


def field_data():
    """Two prescribed concentration fields sampled at identical cell centers."""
    edges = np.linspace(0.0, 1.2, 161)
    centers = (edges[:-1] + edges[1:]) / 2
    x, y = np.meshgrid(centers, centers, indexing="xy")

    def field(shift_m, spread, strength):
        ridge_x = 0.45 + 0.17 * np.sin(4.2 * (y - 0.2)) + shift_m
        plume = np.exp(-((x - ridge_x) / spread) ** 2 - ((y - 0.54) / 0.35) ** 2)
        secondary = np.exp(-((x - 0.87) / 0.14) ** 2 - ((y - 0.80) / 0.18) ** 2)
        return strength * plume + 0.77 * secondary

    reference = field(shift_m=0.0, spread=0.135, strength=2.4)
    prediction = field(shift_m=0.035, spread=0.155, strength=2.22)
    return edges, reference, prediction


def plot_field_comparison():
    edges, reference, prediction = field_data()
    absolute_error = np.abs(prediction - reference)
    field_step = 0.5
    error_step = 0.15
    field_intervals = int(np.ceil(max(reference.max(), prediction.max()) / field_step))
    error_intervals = int(np.ceil(absolute_error.max() / error_step))
    field_ticks = field_step * np.arange(field_intervals + 1)
    error_ticks = error_step * np.arange(error_intervals + 1)
    field_norm = Normalize(vmin=0, vmax=field_ticks[-1])
    error_norm = Normalize(vmin=0, vmax=error_ticks[-1])
    extent = (edges[0], edges[-1], edges[0], edges[-1])

    fig = plt.figure(figsize=size_in_inches(180, 79))
    # Reserve room above square panels for the titles and below for both colorbars.
    layout = fig.add_gridspec(
        2, 3, height_ratios=(1, 0.065), left=0.067, right=0.963,
        bottom=0.182, top=0.895, wspace=0.19, hspace=0.42,
    )
    axes = [fig.add_subplot(layout[0, col]) for col in range(3)]
    panels = (
        (reference, "Reference", "inferno", field_norm),
        (prediction, "Prediction", "inferno", field_norm),
        (absolute_error, "Absolute error", "cividis", error_norm),
    )

    images = []
    for ax, (values, title, cmap, norm) in zip(axes, panels):
        image = ax.imshow(
            values, origin="lower", extent=extent, aspect="equal",
            interpolation="nearest", cmap=cmap, norm=norm,
        )
        images.append(image)
        ax.set_title(title)
        ax.set_xticks([0.0, 0.4, 0.8, 1.2])
        ax.set_yticks([0.0, 0.4, 0.8, 1.2])
        ax.set_xlabel(r"$x$ (m)")
        ax.tick_params(labelleft=ax is axes[0])
    axes[0].set_ylabel(r"$y$ (m)")

    field_bar = fig.add_subplot(layout[1, :2])
    error_bar = fig.add_subplot(layout[1, 2])
    fig.colorbar(
        images[0], cax=field_bar, orientation="horizontal",
        ticks=field_ticks, label=r"Concentration, $c$ (mg L$^{-1}$)",
    )
    fig.colorbar(
        images[2], cax=error_bar, orientation="horizontal",
        ticks=error_ticks, label=r"$|c_{\mathrm{pred}}-c_{\mathrm{ref}}|$ (mg L$^{-1}$)",
    )
    add_panel_letters(fig, axes, "ABC")
    return fig


def profile_data():
    """Prescribed pressure and positive synthetic profiles with smooth deviations."""
    rng = np.random.default_rng(1730)
    radius_m = np.geomspace(0.1, 10, 160)
    reference = 12.0 / (1 + (radius_m / 0.55) ** 1.6)
    log_radius = np.log10(radius_m / 1.0)  # Radius relative to 1 m.

    # A draw supplies one amplitude and one tilt for the entire profile.
    offsets = rng.normal(0, 0.09, size=(40, 1))
    tilts = rng.normal(0, 0.05, size=(40, 1))
    bias = 0.16 * np.sin(2.4 * log_radius) - 0.035
    predictions = reference * np.exp(bias + offsets + tilts * log_radius)
    return radius_m, reference, predictions


def plot_profile():
    radius, reference, predictions = profile_data()
    lower, upper = np.quantile(predictions, (0.16, 0.84), axis=0)
    mean = predictions.mean(axis=0)
    fig, (ax, ratio_ax) = plt.subplots(
        2, 1, sharex=True, height_ratios=(3, 1),
        figsize=size_in_inches(89, 102), layout="constrained",
    )

    ax.plot(radius, reference, "--", color=DARK, linewidth=1.2, label="Reference")
    ax.plot(radius, mean, color=BLUE, linewidth=1.5, label="Mean prediction")
    ax.fill_between(
        radius, lower, upper, color=BLUE, alpha=0.19, linewidth=0,
        label="Pointwise 16th–84th percentiles",
    )
    ax.set_yscale("log")
    ax.set_ylabel(r"Pressure, $p$ (kPa)")
    ax.legend(loc="lower left")

    ratio_ax.axhline(1, color=DARK, linestyle="--", linewidth=1.0)
    ratio_ax.plot(radius, mean / reference, color=BLUE, linewidth=1.5)
    ratio_ax.fill_between(radius, lower / reference, upper / reference,
                          color=BLUE, alpha=0.19, linewidth=0)
    ratio_ax.set_xscale("log")
    ratio_ax.set_xlim(radius[0], radius[-1])
    ratio_ax.set_xticks([0.1, 1.0, 10.0])
    ratio_ax.yaxis.set_major_locator(MaxNLocator(nbins=3))
    ratio_ax.set_xlabel(r"Radius, $r$ (m)")
    ratio_ax.set_ylabel(r"$p/p_{\mathrm{ref}}$")
    add_panel_letters(fig, (ax, ratio_ax), "AB", align_column=True)
    return fig


def save_figure(fig, output_dir, name):
    # Keep the requested page dimensions. Layout is handled before export.
    fig.savefig(output_dir / f"{name}.pdf", dpi=350,
                metadata={"CreationDate": None, "ModDate": None})
    fig.savefig(output_dir / f"{name}.png", dpi=300)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path,
                        default=Path(__file__).resolve().parent / "figures")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    with plt.style.context("default"), plt.rc_context(PAPER_STYLE):
        save_figure(plot_convergence(), args.output_dir, "grid-convergence")
        save_figure(plot_field_comparison(), args.output_dir, "field-comparison")
        save_figure(plot_profile(), args.output_dir, "profile-ratio")


if __name__ == "__main__":
    main()
