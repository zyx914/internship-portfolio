#!/usr/bin/env python3
"""Compute classification metrics from synthetic prediction data using stdlib only."""

from __future__ import annotations

import csv
from pathlib import Path


def ratio(numerator: int, denominator: int) -> float:
    return numerator / denominator if denominator else 0.0


def evaluate(labels: list[str], predictions: list[str]) -> dict[str, object]:
    classes = sorted(set(labels) | set(predictions))
    stats = {
        name: {"tp": 0, "fp": 0, "fn": 0}
        for name in classes
    }

    for truth, prediction in zip(labels, predictions):
        if truth == prediction:
            stats[truth]["tp"] += 1
        else:
            stats[prediction]["fp"] += 1
            stats[truth]["fn"] += 1

    per_class = []
    for name in classes:
        tp = stats[name]["tp"]
        fp = stats[name]["fp"]
        fn = stats[name]["fn"]
        precision = ratio(tp, tp + fp)
        recall = ratio(tp, tp + fn)
        f1 = ratio(2 * precision * recall, precision + recall)
        per_class.append(
            {
                "label": name,
                "precision": precision,
                "recall": recall,
                "f1": f1,
                "support": tp + fn,
            }
        )

    correct = sum(1 for truth, prediction in zip(labels, predictions) if truth == prediction)
    return {
        "accuracy": ratio(correct, len(labels)),
        "macro_f1": sum(item["f1"] for item in per_class) / len(per_class),
        "per_class": per_class,
    }


def main() -> None:
    data_path = Path(__file__).resolve().with_name("synthetic_predictions.csv")
    with data_path.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))

    if not rows:
        raise SystemExit("No data rows found.")

    labels = [row["true_label"] for row in rows]
    model_columns = ["decision_tree", "random_forest", "xgboost"]

    print("Synthetic prediction evaluation")
    print("Important: results demonstrate metric calculation only.\n")
    print("model              accuracy    macro_f1")
    print("-" * 40)

    for column in model_columns:
        predictions = [row[column] for row in rows]
        result = evaluate(labels, predictions)
        print(
            f"{column:<16} "
            f"{result['accuracy']:>10.4f} "
            f"{result['macro_f1']:>10.4f}"
        )


if __name__ == "__main__":
    main()
