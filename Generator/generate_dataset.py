"""Generate the synthetic medical student performance dataset (v1.0.0)."""
from pathlib import Path
import numpy as np
import pandas as pd


def generate_dataset(n_samples: int = 1000, seed: int = 42) -> pd.DataFrame:
    # Legacy RandomState reproduces the original np.random.seed(42) generator.
    rng = np.random.RandomState(seed)
    baseline = rng.normal(loc=65, scale=12, size=n_samples)
    committee_1 = np.clip(baseline + rng.normal(0, 5, n_samples), 0, 100)
    committee_2 = np.clip(baseline + rng.normal(0, 6, n_samples), 0, 100)
    committee_3 = np.clip(baseline + rng.normal(0, 7, n_samples), 0, 100)
    practical = np.clip(baseline + rng.normal(5, 8, n_samples), 0, 100)
    attendance = np.clip(rng.normal(85, 10, n_samples), 30, 100)
    sleep = np.clip(rng.normal(6.5, 1.2, n_samples), 4, 9)
    final = np.clip(
        0.25 * committee_1 + 0.25 * committee_2 + 0.30 * committee_3
        + 0.10 * practical + 0.05 * attendance + 1.5 * (sleep - 6.5)
        + rng.normal(0, 4, n_samples), 0, 100
    )
    return pd.DataFrame({
        "committee_1_score": np.round(committee_1, 1),
        "committee_2_score": np.round(committee_2, 1),
        "committee_3_score": np.round(committee_3, 1),
        "practical_exam_score": np.round(practical, 1),
        "lecture_attendance_rate": np.round(attendance, 1),
        "daily_sleep_hours": np.round(sleep, 1),
        "final_exam_score": np.round(final, 1),
    })


if __name__ == "__main__":
    output = Path(__file__).resolve().parents[1] / "Datasets" / "medical_student_performance.csv"
    output.parent.mkdir(parents=True, exist_ok=True)
    generate_dataset().to_csv(output, index=False, lineterminator="\r\n")
    print(f"Generated {output}")
