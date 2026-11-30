# Medical Student Performance: 1K Synthetic Dataset

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24692404.svg)](https://doi.org/10.5281/zenodo.24692404)
![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-blue.svg)

**1,000 simulated medical student records** for regression, educational data mining, machine learning benchmarking, and reproducibility demonstrations.

> **Synthetic data only.** No actual student records or human participants were used. The associations are designed into the simulation and are not evidence of real-world relationships or causal effects.

## Dataset

`Datasets/medical_student_performance.csv` contains 1,000 rows, seven numeric columns, and no missing values.

| Column | Meaning |
| --- | --- |
| `committee_1_score` | First committee exam score (0–100) |
| `committee_2_score` | Second committee exam score (0–100) |
| `committee_3_score` | Third committee exam score (0–100) |
| `practical_exam_score` | Practical exam score (0–100) |
| `lecture_attendance_rate` | Simulated attendance percentage (30–100) |
| `daily_sleep_hours` | Simulated daily sleep hours (4–9) |
| `final_exam_score` | Simulated final exam score (0–100); regression target |

## Reproduce

Requires Python 3.10+.

```bash
python -m pip install -r Generator/requirements.txt
python Generator/generate_dataset.py
python -m unittest discover -s tests -v
```

The generator uses NumPy's legacy `RandomState` with seed `42` to reproduce the original data generation order. It samples baseline academic ability from N(65, 12), adds exam-specific noise, independently samples attendance and sleep, and constructs the final score from fixed coefficients and N(0, 4) noise. Scores are clipped to the specified ranges and rounded to one decimal.

## Provenance and limitations

The data were created using Python, NumPy and pandas; the original Turkish column labels were translated to English without modifying the numeric observations. There are no external source records, no personally identifying information, and no empirical medical education findings. High predictive performance mainly reflects the predefined target-generation formula. Do not use this dataset to evaluate actual students or infer causal effects of sleep or attendance.

## Citation

Turan, Sefa Cem (2026). *Medical Student Performance: 1K Synthetic Dataset* (Version 1.0.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.24692404

The Zenodo DOI is reserved and will resolve after the Zenodo record is published.

## License

© 2026 Sefa Cem Turan. Dataset and accompanying materials are shared under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Attribution is required.
