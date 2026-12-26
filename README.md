
# Sea Level Predictor

freeCodeCamp **Data Analysis with Python** certification project analyzing global average sea level change (1880–2014) and projecting trends through 2050.

## Overview

- Plots a scatter chart of `Year` vs. `CSIRO Adjusted Sea Level` from `epa-sea-level.csv`.
- Fits two linear regression lines with `scipy.stats.linregress` extending to 2050: one using all available years and one using data from 2000 onward.
- Saves the output chart to `sea_level_plot.png`.

## Project Structure

- `sea_level_predictor.py` — Scatter plot and regression line generator (`draw_plot`)
- `epa-sea-level.csv` — EPA/CSIRO sea level dataset
- `sea_level_plot.png` — Generated prediction chart
- `main.py` — Entry point and test runner
- `test_module.py` — Unit tests

## Setup & Usage

```bash
python -m pip install pandas numpy matplotlib scipy
python main.py
