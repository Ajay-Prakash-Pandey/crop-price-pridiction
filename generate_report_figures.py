from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch


BASE_DIR = Path(__file__).resolve().parent
OUT_DIR = BASE_DIR / "report_assets"
OUT_DIR.mkdir(exist_ok=True)


def add_box(ax, x, y, w, h, text, fc="#eef6ea", ec="#2f7d32", fontsize=11):
    box = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.02,rounding_size=0.03",
        linewidth=2,
        edgecolor=ec,
        facecolor=fc,
    )
    ax.add_patch(box)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fontsize, wrap=True)


def add_arrow(ax, x1, y1, x2, y2, color="#375a2d"):
    arrow = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=16, linewidth=2, color=color)
    ax.add_patch(arrow)


def setup_canvas(title):
    fig, ax = plt.subplots(figsize=(14, 8))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    ax.text(0.5, 0.96, title, ha="center", va="center", fontsize=18, fontweight="bold")
    return fig, ax


def save(fig, name):
    path = OUT_DIR / name
    fig.tight_layout()
    fig.savefig(path, dpi=200, bbox_inches="tight")
    plt.close(fig)


def architecture_diagram():
    fig, ax = setup_canvas("Figure 1. FARMAI Architecture Diagram")
    add_box(ax, 0.07, 0.60, 0.18, 0.16, "User Browser\n(Student / Farmer / Admin)")
    add_box(ax, 0.32, 0.60, 0.18, 0.16, "Flask Web Layer\nRoutes + Templates")
    add_box(ax, 0.57, 0.74, 0.20, 0.12, "JSON Data Layer\nindia_profile.json", fc="#f7f3e8")
    add_box(ax, 0.57, 0.54, 0.20, 0.12, "Application Logic\nPricing + Forecasting", fc="#e8f3f7")
    add_box(ax, 0.57, 0.34, 0.20, 0.12, "SQLite Database\nobservations table", fc="#f8ecec")
    add_box(ax, 0.82, 0.54, 0.13, 0.12, "HTML Output\nTables + Summary", fc="#eef0fb")
    add_arrow(ax, 0.25, 0.68, 0.32, 0.68)
    add_arrow(ax, 0.50, 0.68, 0.57, 0.80)
    add_arrow(ax, 0.50, 0.68, 0.57, 0.60)
    add_arrow(ax, 0.50, 0.68, 0.57, 0.40)
    add_arrow(ax, 0.77, 0.60, 0.82, 0.60)
    add_arrow(ax, 0.82, 0.54, 0.50, 0.54)
    ax.text(0.50, 0.20, "The system combines static agricultural profiles, stored observations,\nand a lightweight seasonal regression model to generate results.", ha="center", fontsize=11)
    save(fig, "figure_1_architecture.png")


def data_flow_diagram():
    fig, ax = setup_canvas("Figure 2. FARMAI System Data Flow Diagram")
    add_box(ax, 0.05, 0.55, 0.16, 0.14, "User Input\nState, Crop,\nClimate, Price")
    add_box(ax, 0.28, 0.55, 0.17, 0.14, "Input Processing\nValidation + Parsing", fc="#eef0fb")
    add_box(ax, 0.52, 0.72, 0.18, 0.12, "Current Price Engine", fc="#e8f3f7")
    add_box(ax, 0.52, 0.52, 0.18, 0.12, "Observation Save /\nRetrieve Engine", fc="#f8ecec")
    add_box(ax, 0.52, 0.32, 0.18, 0.12, "Forecast Engine", fc="#f7f3e8")
    add_box(ax, 0.78, 0.55, 0.17, 0.14, "Rendered Output\nPrice / Forecast /\nProduction", fc="#eef6ea")
    add_arrow(ax, 0.21, 0.62, 0.28, 0.62)
    add_arrow(ax, 0.45, 0.62, 0.52, 0.78)
    add_arrow(ax, 0.45, 0.62, 0.52, 0.58)
    add_arrow(ax, 0.45, 0.62, 0.52, 0.38)
    add_arrow(ax, 0.70, 0.78, 0.78, 0.62)
    add_arrow(ax, 0.70, 0.58, 0.78, 0.62)
    add_arrow(ax, 0.70, 0.38, 0.78, 0.62)
    ax.text(0.5, 0.14, "Input values are processed once and reused across multiple output sections in the report interface.", ha="center", fontsize=11)
    save(fig, "figure_2_data_flow.png")


def database_schema():
    fig, ax = setup_canvas("Figure 3. Database Schema of Observations Table")
    add_box(ax, 0.28, 0.18, 0.44, 0.62, "observations\n\nid : INTEGER (PK)\nobserved_at : TEXT\nstate : TEXT\nregion : TEXT\ncrop : TEXT\nclimate_condition : TEXT\nprice_per_quintal : REAL\nsource : TEXT", fc="#f8ecec", fontsize=13)
    ax.text(0.5, 0.10, "SQLite is used for local persistence of user-entered and system-suggested values.", ha="center", fontsize=11)
    save(fig, "figure_3_database_schema.png")


def workflow_diagram():
    fig, ax = setup_canvas("Figure 4. Forecast Workflow")
    add_box(ax, 0.05, 0.58, 0.14, 0.14, "Load JSON\nProfiles")
    add_box(ax, 0.23, 0.58, 0.14, 0.14, "Select Focus\nState/Crop")
    add_box(ax, 0.41, 0.58, 0.14, 0.14, "Generate\nSynthetic History")
    add_box(ax, 0.59, 0.58, 0.14, 0.14, "Merge Saved\nObservations")
    add_box(ax, 0.77, 0.58, 0.14, 0.14, "Predict Next\n12 Months")
    for x1, x2 in [(0.19, 0.23), (0.37, 0.41), (0.55, 0.59), (0.73, 0.77)]:
        add_arrow(ax, x1, 0.65, x2, 0.65)
    ax.text(0.5, 0.32, "Seasonality is modeled using sine and cosine features.\nRecent saved observations influence future forecasting.", ha="center", fontsize=12)
    save(fig, "figure_4_workflow.png")


def main():
    architecture_diagram()
    data_flow_diagram()
    database_schema()
    workflow_diagram()
    print(OUT_DIR)


if __name__ == "__main__":
    main()
