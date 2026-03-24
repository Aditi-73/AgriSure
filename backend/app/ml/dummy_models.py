from __future__ import annotations


class DummyCropModel:
    classes_ = ["rice", "wheat", "maize", "cotton", "chickpea"]

    def predict_proba(self, x):
        rows = []
        for sample in x:
            base = [0.4, 0.25, 0.2, 0.1, 0.05]
            factor = float(sample[0] + sample[1] + sample[2]) / 300.0
            delta = [0.1 * factor, -0.05 * factor, -0.02 * factor, -0.01 * factor, -0.02 * factor]
            adj = [min(max(base[i] + delta[i], 0.01), 0.95) for i in range(len(base))]
            total = sum(adj)
            adj = [v / total for v in adj]
            rows.append(adj)
        return rows


class DummyRiskModel:
    def predict_proba(self, x):
        rows = []
        for sample in x:
            score = min(max(sum(sample[:3]) / 300.0, 0.01), 0.99)
            rows.append([1 - score, score])
        return rows
