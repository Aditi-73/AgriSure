from typing import Any


def analyze_soil(data: dict[str, float]) -> dict[str, Any]:
    score = 100.0
    issues = []

    if data["n"] < 40:
        score -= 15
        issues.append("Nitrogen deficiency")
    if data["p"] < 20:
        score -= 10
        issues.append("Phosphorus deficiency")
    if data["k"] < 20:
        score -= 10
        issues.append("Potassium deficiency")
    if not 6.0 <= data["ph"] <= 7.5:
        score -= 20
        issues.append("pH out of optimum range")
    if data["organic_carbon"] < 0.5:
        score -= 15
        issues.append("Low organic carbon")

    health = "Good" if score >= 75 else "Moderate" if score >= 50 else "Poor"

    return {
        "soil_health_score": round(max(score, 0), 2),
        "health_category": health,
        "deficiencies": issues,
        "suitable_crops": ["wheat", "paddy", "soybean", "groundnut"],
        "fertilizer_recommendations": [
            "Apply well-decomposed FYM at 5-10 tons/acre.",
            "Use balanced NPK based on soil-test values.",
            "Split nitrogen applications in 2-3 doses.",
        ],
    }
