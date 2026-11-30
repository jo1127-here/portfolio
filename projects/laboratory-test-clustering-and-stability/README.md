# Laboratory Test Clustering and Stability

This exploratory project groups laboratory tests by their patient-level measurement profiles and checks how sensitive the groups are to K-means initialization. Each observation in the clustering model is a **laboratory test**.

## Research question

Which laboratory tests have similar standardized measurement profiles across patients, and how consistently do those groups recur across random seeds?

## Dataset and analysis scope

The original notebooks use credentialed clinical laboratory records in `labevents.csv` and a test dictionary in `d_labitems.csv`. The file names and column schema match the hospital module of [MIMIC-IV on PhysioNet](https://physionet.org/content/mimiciv/). The notebook does not record the dataset release, so the exact version used in the original analysis is unverified.

| Input | Role |
| --- | --- |
| `labevents.csv` | Numeric laboratory results and measurement units. Patient and item keys allow repeated measurements for the same patient and test to be aggregated locally. |
| `d_labitems.csv` | Optional dictionary that maps item IDs to human-readable test labels. |

The repository presents the revised workflow and a synthetic demonstration. The clinical data were used in the original exploratory notebooks, and results from the revised pipeline on those data are pending a local rerun.

## Workflow

1. **Validate measurements.** Keep finite numeric results with valid keys and a recorded unit. Exclude tests recorded in multiple units to avoid combining incompatible values.
2. **Build test profiles.** Average repeated measurements per patient and test. Keep nonconstant tests that meet the coverage threshold, which defaults to 50%.
3. **Standardize and impute.** Scale each test across its observed patients and fill residual missing values with that test’s median. Transpose the matrix so each row represents one test.
4. **Compare K-means solutions.** Fit each candidate cluster count using five fixed seeds. Select the count with the highest mean silhouette and report the mean of all pairwise adjusted Rand indices (ARI) to quantify agreement across seeds.

## Illustrative result

The [diagnostic figure](outputs/laboratory-test-clustering-stability-diagnostics.png) and [scores CSV](outputs/laboratory-test-clustering-stability-diagnostics.csv) were generated from synthetic measurement profiles with varying scales and missing values. In this run, three clusters achieved the highest mean silhouette (0.421), and the mean pairwise ARI at that setting was 1.00. These numbers describe the workflow demonstration.

## Repository contents

- [`cluster_laboratory_tests_and_evaluate_stability.py`](cluster_laboratory_tests_and_evaluate_stability.py) contains the revised pipeline.
- [`outputs/`](outputs) contains the synthetic diagnostic figure and scores.

## Running locally

With authorized access to the source data, install the dependencies and point the script to local files:

```sh
python -m pip install numpy pandas scikit-learn matplotlib
python cluster_laboratory_tests_and_evaluate_stability.py /path/to/labevents.csv \
  --dictionary /path/to/d_labitems.csv --output /path/to/local-results
```

The script writes cluster-count diagnostics, test-level assignments, and a diagnostic figure. Keep runs on clinical data in a local output directory and review derived results under the applicable data use agreement before sharing.

## Limitations

- Testing patterns may reflect clinical ordering practices. Coverage filtering and median imputation can affect the distances between tests.
- Averaging repeated results removes temporal information.
- ARI here measures agreement across random initializations on a fixed input matrix. Cohort sensitivity and clinical interpretation require separate evaluation.

## My contributions

I built the exploratory workflow for preparing lab-test profiles, comparing cluster counts, and visualizing clustering diagnostics. The portfolio version adds unit checks and test-wise scaling, and compares stability across all pairs of random seeds.

## Data availability and responsible sharing

Clinical source records require authorized access through [PhysioNet](https://physionet.org/content/mimiciv/) and are subject to the applicable data use agreement. The public repository contains the analysis code and synthetic outputs only. Raw laboratory events, patient identifiers, patient-level derived matrices, and executed notebooks containing clinical outputs are excluded. The synthetic profiles were generated independently of the clinical records.
