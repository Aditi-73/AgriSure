def build_advisory(crop: str, season: str, risk_level: str) -> dict:
    fertilizer = [
        f"For {crop}, apply basal dose before sowing.",
        "Use a split schedule for nitrogen to minimize leaching.",
        "Add micronutrients (Zn/B) where deficiency is known.",
    ]
    irrigation = [
        f"During {season}, irrigate early morning to reduce evaporation.",
        "Use moisture threshold triggers from field sensors or manual checks.",
        "Increase frequency during flowering and grain filling stages.",
    ]
    pest = [
        "Scout fields every 5-7 days and record pest incidence.",
        "Prioritize IPM: traps, biocontrol, and targeted spraying.",
        f"Current weather risk is {risk_level}; keep preventive fungicide ready.",
    ]
    return {
        "fertilizer": fertilizer,
        "irrigation": irrigation,
        "pest_control": pest,
    }
