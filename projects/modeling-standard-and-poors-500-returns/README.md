# Modeling Standard & Poor’s 500 Returns

The [analysis notebook](modeling_standard_and_poors_500_returns.ipynb) builds market features from Yahoo Finance, checks identifiability under a lagged sector-level causal graph, and explores coefficient estimates using Graphical RICA and cross-moment estimation.

The [coefficient CSV](outputs/standard_and_poors_500_coefficient_comparison.csv) reproduces the saved notebook output at its displayed precision. The portfolio shows selected estimates by method. The estimates depend on graph assumptions and the full graph was not identified in the unknown-graph check.

## Data and scope

The notebook downloads historical market series from Yahoo Finance for the S&P 500, sector ETFs, and selected market indicators. The repository includes the analysis notebook and a saved coefficient summary. The figure on the portfolio uses selected rows from that summary.

## Workflow and contribution

I constructed lagged market features and a sector-level directed graph, checked graph identifiability, and compared Graphical RICA with cross-moment estimation. The published chart shows the coefficient sign and magnitude for the selected terms.

## Running locally

Open the notebook with Jupyter, install NumPy, pandas, yfinance, scikit-learn, NetworkX, PyTorch, and Matplotlib, and run its cells in order. The data download requires internet access. Vendor histories may change, so a rerun may differ from the archived output.

## Limitations and data availability

The estimators use different input timing and assumptions. Coefficients are exploratory and depend on the graph specification. Market histories are obtained from [Yahoo Finance](https://finance.yahoo.com/), and the repository distributes the notebook and processed coefficient summary.
