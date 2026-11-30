"""Cluster lab tests using standardized patient-level measurement profiles."""

import argparse
from itertools import combinations
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, silhouette_score

SEEDS = (42, 123, 456, 789, 1011)
KEYS = ["subject_id", "itemid", "valueuom"]


def patient_profiles(path, min_coverage):
    summaries = []
    for chunk in pd.read_csv(path, usecols=KEYS + ["valuenum"],
                             dtype={key: "string" for key in KEYS}, chunksize=200_000):
        chunk["valueuom"] = chunk["valueuom"].str.strip().replace("", pd.NA)
        chunk["valuenum"] = pd.to_numeric(chunk["valuenum"], errors="coerce")
        chunk = chunk.loc[np.isfinite(chunk["valuenum"])].dropna(subset=KEYS)
        summaries.append(chunk.groupby(KEYS)["valuenum"].agg(["sum", "count"]))
    if not summaries:
        raise ValueError("The lab file has no rows.")
    totals = pd.concat(summaries).groupby(level=KEYS).sum().reset_index()
    if totals.empty:
        raise ValueError("No valid numeric measurements with known units.")
    units = totals.groupby("itemid")["valueuom"].nunique()
    totals = totals[totals["itemid"].isin(units[units == 1].index)].copy()
    if totals.empty:
        raise ValueError("No items have a single consistent unit.")
    totals["mean"] = totals["sum"] / totals["count"]
    matrix = totals.pivot(index="subject_id", columns="itemid", values="mean")
    keep = (matrix.notna().mean() >= min_coverage) & (matrix.std(ddof=0) > 0)
    matrix = matrix.loc[:, keep]
    if matrix.shape[1] < 3:
        raise ValueError("At least three nonconstant lab tests must meet the coverage threshold.")
    standardized = (matrix - matrix.mean()) / matrix.std(ddof=0)
    return standardized.fillna(standardized.median()).T


def evaluate(profiles, max_k):
    scores = []
    labels_by_k = {}
    for k in range(2, min(max_k, len(profiles) - 1) + 1):
        labels = [KMeans(n_clusters=k, n_init=10, random_state=seed)
                  .fit_predict(profiles) for seed in SEEDS]
        if any(len(np.unique(values)) != k for values in labels):
            continue
        silhouettes = [silhouette_score(profiles, values) for values in labels]
        aris = [adjusted_rand_score(a, b) for a, b in combinations(labels, 2)]
        scores.append({"k": k, "mean_silhouette": np.mean(silhouettes),
                       "mean_seed_ari": np.mean(aris)})
        labels_by_k[k] = labels[0]
    if not scores:
        raise ValueError("No candidate produced the requested number of distinct clusters.")
    diagnostics = pd.DataFrame(scores)
    best_k = int(diagnostics.loc[diagnostics["mean_silhouette"].idxmax(), "k"])
    return diagnostics, best_k, labels_by_k[best_k]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("events", type=Path, help="CSV with subject_id, itemid, valueuom and valuenum")
    parser.add_argument("--dictionary", type=Path, help="Optional itemid and label CSV")
    parser.add_argument("--output", type=Path, required=True, help="Directory for aggregate outputs")
    parser.add_argument("--min-coverage", type=float, default=0.5)
    parser.add_argument("--max-k", type=int, default=9)
    parser.add_argument("--synthetic", action="store_true", help="Label the figure as a synthetic demonstration")
    args = parser.parse_args()
    if not 0 < args.min_coverage <= 1 or args.max_k < 2:
        parser.error("min-coverage must be in (0, 1] and max-k must be at least 2")
    profiles = patient_profiles(args.events, args.min_coverage)
    diagnostics, best_k, labels = evaluate(profiles, args.max_k)
    assignments = pd.DataFrame({"itemid": profiles.index, "cluster": labels + 1})
    if args.dictionary:
        dictionary = pd.read_csv(args.dictionary, usecols=["itemid", "label"],
                                 dtype={"itemid": "string"})
        assignments = assignments.merge(dictionary, on="itemid", how="left", validate="one_to_one")
    args.output.mkdir(parents=True, exist_ok=True)
    diagnostics.to_csv(args.output / "laboratory-test-clustering-stability-diagnostics.csv", index=False)
    assignments.to_csv(args.output / "lab-test-assignments.csv", index=False)
    fig, axes = plt.subplots(1, 2, figsize=(9, 4), layout="constrained", facecolor="#f5f7fd")
    for ax, metric, title, color in zip(
        axes, ["mean_silhouette", "mean_seed_ari"],
        ["Mean silhouette", "Mean pairwise ARI"], ["#413385", "#176e69"]
    ):
        ax.set_facecolor("#f5f7fd")
        ax.plot(diagnostics["k"], diagnostics[metric], "o-", color=color, linewidth=2)
        ax.axvline(best_k, color="#77728d", linestyle=":", alpha=.8)
        ax.set(xlabel="Number of clusters", ylabel=title, xticks=diagnostics["k"])
        ax.grid(axis="y", alpha=.2)
        ax.spines[["top", "right"]].set_visible(False)
    if args.synthetic:
        fig.suptitle("Synthetic lab profiles · workflow demonstration")
    fig.savefig(args.output / "laboratory-test-clustering-stability-diagnostics.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    main()
