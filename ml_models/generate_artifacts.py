from __future__ import annotations

import pickle
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from backend.app.ml.dummy_models import DummyCropModel, DummyRiskModel


def main() -> None:
    root = Path(__file__).resolve().parent

    crop_model_path = root / "crop_recommendation" / "crop_rf.pkl"
    crop_model_path.parent.mkdir(parents=True, exist_ok=True)
    with crop_model_path.open("wb") as f:
        pickle.dump(DummyCropModel(), f)

    risk_model_path = root / "risk_prediction" / "risk_xgb.pkl"
    risk_model_path.parent.mkdir(parents=True, exist_ok=True)
    with risk_model_path.open("wb") as f:
        pickle.dump(DummyRiskModel(), f)

    # Placeholder .h5 file to keep deployment structure ready for PlantVillage CNN weights.
    disease_model_path = root / "disease_detection" / "disease_cnn.h5"
    disease_model_path.parent.mkdir(parents=True, exist_ok=True)
    disease_model_path.write_text("placeholder: replace with trained Keras .h5 model", encoding="utf-8")


if __name__ == "__main__":
    main()
