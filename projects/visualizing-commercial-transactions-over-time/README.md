# Visualizing Commercial Transactions over Time

The [interactive lab](interactive-visualization/index.html) visualizes 60 days of assignment transaction data. It uses a D3 network layout, a day slider, and playback to show how active companies and links change. The [data folder](data) contains the company and transaction CSVs.

## Question, workflow, and contribution

How does the observed transaction network change day by day? I grouped the assignment transactions by date and built a D3 network with a day slider and playback. The counters report active companies, links, and total transaction value for the selected day.

## Data availability and limitations

The included CSVs are the company and 60-day transaction inputs distributed with the STATS 401 assignment. The files are included for reproducing this course visualization. The source material does not establish how representative the exercise is of actual commercial networks.

## Running locally

Serve the repository over HTTP and open the lab page. The interactive view loads the bundled CSVs and shared D3 library.
