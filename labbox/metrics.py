"""Small, dependency-free metrics with explicit empty/undefined behavior.

All resampling is local and seeded. The functions do not establish causality or
independence of observations; users must select the appropriate analysis unit.
"""

from __future__ import annotations

from collections import Counter
import math
import random
import statistics
from typing import Iterable, Sequence


def _aligned(left: Iterable, right: Iterable) -> tuple[list, list]:
    a, b = list(left), list(right)
    if len(a) != len(b):
        raise ValueError("Inputs must contain the same number of observations")
    return a, b


def _numbers(values: Iterable[float]) -> list[float]:
    out = list(values)
    if any(isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x)
           for x in out):
        raise ValueError("Observations must be finite numbers, not booleans")
    return [float(x) for x in out]


def accuracy(expected: Sequence, predicted: Sequence) -> float | None:
    """Exact-match accuracy; None when there are no observations."""
    truth, guesses = _aligned(expected, predicted)
    return sum(a == b for a, b in zip(truth, guesses)) / len(truth) if truth else None


def classification_metrics(expected: Sequence, predicted: Sequence) -> dict:
    """Macro scores over the union of observed and predicted labels.

    A class with no predicted positives has precision zero. A class with no true
    positives has recall zero. Empty inputs have undefined (None) scores.
    """
    truth, guesses = _aligned(expected, predicted)
    if not truth:
        return {"accuracy": None, "macro_precision": None, "macro_recall": None,
                "macro_f1": None, "sample_count": 0}
    labels = sorted(set(truth) | set(guesses), key=repr)
    scores = []
    for label in labels:
        tp = sum(a == label and b == label for a, b in zip(truth, guesses))
        fp = sum(a != label and b == label for a, b in zip(truth, guesses))
        fn = sum(a == label and b != label for a, b in zip(truth, guesses))
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        scores.append((precision, recall, f1))
    return {"accuracy": accuracy(truth, guesses),
            "macro_precision": statistics.mean(row[0] for row in scores),
            "macro_recall": statistics.mean(row[1] for row in scores),
            "macro_f1": statistics.mean(row[2] for row in scores),
            "sample_count": len(truth)}


def mean_reciprocal_rank(rankings: Sequence[Sequence], relevant: Sequence[Sequence]) -> float | None:
    """Mean reciprocal rank of the first relevant result; misses score zero.

    Queries without relevant documents are also zero. Empty query collections
    produce None. Duplicate ranked documents do not create additional hits.
    """
    rows, golds = _aligned(rankings, relevant)
    if not rows:
        return None
    scores = []
    for ranking, gold in zip(rows, golds):
        wanted = set(gold)
        scores.append(next((1.0 / i for i, doc in enumerate(ranking, 1) if doc in wanted), 0.0))
    return statistics.mean(scores)


def recall_at_k(rankings: Sequence[Sequence], relevant: Sequence[Sequence], k: int = 3) -> float | None:
    """Macro recall@k; exclude queries with no gold documents (undefined recall)."""
    if isinstance(k, bool) or not isinstance(k, int) or k < 1:
        raise ValueError("k must be a positive integer")
    rows, golds = _aligned(rankings, relevant)
    scores = []
    for ranking, gold in zip(rows, golds):
        wanted = set(gold)
        if wanted:
            scores.append(len(set(ranking[:k]) & wanted) / len(wanted))
    return statistics.mean(scores) if scores else None


def cohen_kappa(rater_a: Sequence, rater_b: Sequence) -> float | None:
    """Unweighted Cohen's kappa for two complete, aligned categorical ratings.

    Returns None for empty inputs or when expected agreement is one. In the
    latter case kappa is undefined, including unanimous identical ratings.
    """
    a, b = _aligned(rater_a, rater_b)
    if not a:
        return None
    ca, cb, n = Counter(a), Counter(b), len(a)
    observed = sum(x == y for x, y in zip(a, b)) / n
    expected = sum(ca[label] * cb[label] for label in set(a) | set(b)) / (n * n)
    return (observed - expected) / (1.0 - expected) if expected < 1.0 else None


def _quantile(sorted_values: Sequence[float], probability: float) -> float:
    position = (len(sorted_values) - 1) * probability
    lower = int(math.floor(position))
    upper = int(math.ceil(position))
    return sorted_values[lower] + (sorted_values[upper] - sorted_values[lower]) * (position - lower)


def paired_summary(before: Sequence[float], after: Sequence[float], *, seed: int = 42,
                   resamples: int = 2000, confidence: float = 0.95) -> dict:
    """Descriptive paired changes and seeded percentile-bootstrap mean interval.

    Difference direction is after minus before. Intervals resample complete
    pairs and assume pairs are independent. Do not apply them to students as
    independent units when the intervention was assigned to pods. No interval
    or standardized change is reported for fewer than two pairs.
    """
    left, right = _aligned(before, after)
    a, b = _numbers(left), _numbers(right)
    if isinstance(resamples, bool) or not isinstance(resamples, int) or resamples < 100:
        raise ValueError("At least 100 bootstrap resamples are required")
    if isinstance(confidence, bool) or not isinstance(confidence, (int, float)) or not 0 < confidence < 1:
        raise ValueError("confidence must lie strictly between zero and one")
    n = len(a)
    if not n:
        return {"n": 0, "mean_before": None, "mean_after": None, "mean_change": None,
                "median_change": None, "sd_change": None, "standardized_change": None,
                "ci_low": None, "ci_high": None, "confidence": confidence,
                "bootstrap_resamples": 0}
    delta = [y - x for x, y in zip(a, b)]
    mean_change = statistics.mean(delta)
    sd = statistics.stdev(delta) if n > 1 else None
    lo = hi = None
    if n > 1:
        rng = random.Random(seed)
        samples = sorted(statistics.mean(rng.choices(delta, k=n)) for _ in range(resamples))
        alpha = (1 - confidence) / 2
        lo, hi = _quantile(samples, alpha), _quantile(samples, 1 - alpha)
    return {"n": n, "mean_before": statistics.mean(a), "mean_after": statistics.mean(b),
            "mean_change": mean_change, "median_change": statistics.median(delta),
            "sd_change": sd, "standardized_change": mean_change / sd if sd else None,
            "ci_low": lo, "ci_high": hi, "confidence": confidence,
            "bootstrap_resamples": resamples if n > 1 else 0}
