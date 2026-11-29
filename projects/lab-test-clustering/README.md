# Lab-Test Clustering & Stability

This exploratory analysis asks whether lab tests have similar measurement profiles across patients and whether the resulting groups persist across random initializations. Each cluster member is a lab test.

The revised script reads numeric results from a local lab-events CSV. It excludes records with missing units and excludes items recorded in multiple units rather than combining incompatible values. It averages repeated measurements per patient and test, filters on coverage, standardizes each test across its observed patients, and median-imputes residual gaps before transposing the matrix. The script compares K-means solutions across five fixed seeds, selects k by mean silhouette, and reports mean pairwise adjusted Rand index (ARI) to quantify sensitivity to initialization. ARI here measures seed stability on a fixed matrix.

## Run with authorized local data

From this directory, with NumPy, pandas, scikit-learn and Matplotlib installed:

```sh
python cluster_lab_tests.py /path/to/labevents.csv --dictionary /path/to/d_labitems.csv --output /path/to/local-results
```

The lab events file needs `subject_id`, `itemid`, `valueuom`, and `valuenum`. The optional dictionary provides `itemid` and `label`. Use a local output directory for clinical results. The script exports test-level assignments and aggregate diagnostics without patient rows. Source clinical data are credentialed-access and excluded from this repository.

The [example figure](outputs/cluster-diagnostics.png) and [diagnostics CSV](outputs/cluster-diagnostics.csv) were produced from synthetic data for an end-to-end workflow check. Clinical results from the revised code are pending a rerun.
