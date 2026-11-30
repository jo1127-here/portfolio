# Mapping the Global Economy

The [interactive lab](interactive-visualization/index.html) links a GDP choropleth and a circle cartogram for the 50 included economies. Use the country selector to highlight an economy in both views, or switch the choropleth between linear and logarithmic color scales.

The [GDP CSV](data/top_fifty_economies_by_gross_domestic_product_2025.csv), [geography files](interactive-visualization/data), and [preparation script](interactive-visualization/prepare_economy_and_country_boundary_data.py) are included.

## Question, workflow, and contribution

How does the ordering of GDP values look when encoded by map color versus circle area? I linked a D3 choropleth and circle cartogram so that selecting an economy highlights it in both views. The choropleth provides linear and logarithmic color scales.

## Data availability and limitations

The repository includes the prepared top-50 GDP table from the [IMF World Economic Outlook, October 2025](https://www.imf.org/en/Publications/WEO/weo-database/2025/October), geographic boundaries from [geo-countries](https://github.com/datasets/geo-countries), and a join report. The charts compare total nominal GDP among the included economies. Economies outside the sample do not have an encoded GDP value.

## Running locally

Serve the repository over HTTP and open the lab page. It loads the bundled GDP CSV, geographic boundaries, and shared D3 library.
