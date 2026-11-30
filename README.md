# Data Science Portfolio

Selected projects in biomedical data science, statistical modeling, and interactive visualization. Browse the [live portfolio](https://jo1127-here.github.io/portfolio/). Project directories contain their source, documentation, and shareable results.

## Projects

| Project | Methods | Source and results |
| --- | --- | --- |
| Electrocardiogram Features and Diagnosis Associations | Patient random-intercept models and BH-FDR correction | [Project guide](projects/ecg-icd/README.md) · [Forest plot and screening CSV](projects/ecg-icd/outputs) |
| Electrocardiogram Waveform Detection | Lead II filtering, Engzee detection, and R-anchored P/T detection | [Notebook and LUDB evaluation](projects/ecg-waveform/README.md) |
| Positron Emission Tomography and Computed Tomography Alignment | SimpleITK resampling, geometry checks, and multimodal overlays | [Python script and run instructions](projects/pet-ct/README.md) · [Axial alignment figure](projects/pet-ct/outputs/pet-ct-voxel-grid-alignment.png) |
| Laboratory Test Clustering and Stability | Test-wise standardization, K-means, silhouette and seed stability | [Dataset, access, and synthetic demonstration](projects/lab-test-clustering/README.md) |
| Mapping Topics in a University Bulletin | MiniLM embeddings, UMAP, K-means, TF-IDF, and D3.js | [Project guide and outputs](projects/stats401-lab8/README.md) |
| Visualizing Commercial Transactions over Time | D3 temporal transaction network and playback | [Lab page and data](projects/stats401-lab7) |
| Mapping the Global Economy | Linked GDP choropleth and cartogram | [Lab page, data, and preparation script](projects/stats401-lab9) |
| Modeling Standard & Poor’s 500 Returns | Lagged causal graph, FastICA, Graphical RICA, and cross-moment estimation | [Notebook and coefficient outputs](projects/stats302/README.md) |

Clinical records and PET/CT source images require separate data access. The portfolio uses ECG–ICD model-level summaries and a PET/CT axial alignment figure.
