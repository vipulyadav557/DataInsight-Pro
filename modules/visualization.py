from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

def create_chart(df, chart_type, x_col=None, y_col=None, title=None, output_path=None):
    fig, ax = plt.subplots(figsize=(9, 5.5), dpi=120)
    title = title or f"{chart_type.title()} Chart"
    if chart_type in {"bar", "line", "scatter", "box"}:
        if not x_col or x_col not in df.columns:
            raise ValueError("Select a valid X column.")
        if chart_type == "box":
            values = pd.to_numeric(df[x_col], errors="coerce").dropna()
            if values.empty: raise ValueError("Box plot requires numeric data.")
            ax.boxplot(values)
            ax.set_ylabel(x_col)
        else:
            if not y_col or y_col not in df.columns:
                raise ValueError("Select a valid Y column.")
            if chart_type == "bar":
                grouped = df.groupby(x_col, dropna=False)[y_col].mean().head(30)
                ax.bar(grouped.index.astype(str), grouped.values)
                ax.tick_params(axis="x", rotation=35)
            elif chart_type == "line":
                ax.plot(df[x_col].astype(str).head(500), pd.to_numeric(df[y_col], errors="coerce").head(500), marker="o", linewidth=1.5)
                ax.tick_params(axis="x", rotation=35)
            else:
                ax.scatter(pd.to_numeric(df[x_col], errors="coerce"), pd.to_numeric(df[y_col], errors="coerce"), alpha=.7)
            ax.set_xlabel(x_col); ax.set_ylabel(y_col)
    elif chart_type == "histogram":
        col = x_col
        if not col: raise ValueError("Select a column.")
        vals = pd.to_numeric(df[col], errors="coerce").dropna()
        if vals.empty: raise ValueError("Histogram requires numeric data.")
        ax.hist(vals, bins="auto", edgecolor="white")
        ax.set_xlabel(col); ax.set_ylabel("Frequency")
    elif chart_type == "pie":
        col = x_col
        if not col: raise ValueError("Select a column.")
        counts = df[col].astype(str).value_counts().head(12)
        if counts.empty: raise ValueError("No values to chart.")
        ax.pie(counts.values, labels=counts.index, autopct="%1.1f%%", startangle=90)
        ax.axis("equal")
    elif chart_type == "heatmap":
        numeric = df.select_dtypes(include=np.number)
        if numeric.shape[1] < 2: raise ValueError("Heatmap requires at least two numeric columns.")
        corr = numeric.corr()
        image = ax.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
        ax.set_xticks(range(len(corr.columns)), corr.columns, rotation=40, ha="right")
        ax.set_yticks(range(len(corr.columns)), corr.columns)
        fig.colorbar(image, ax=ax)
    else:
        raise ValueError("Unsupported chart type.")
    ax.set_title(title)
    if chart_type not in {"pie", "heatmap"}:
        ax.grid(axis="y", alpha=.2)
    fig.tight_layout()
    if output_path:
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(output_path, bbox_inches="tight")
    return fig

def save_chart(fig, path):
    fig.savefig(path, bbox_inches="tight")
