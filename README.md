# Overlayer: a time-series visualization tool

Laura Troyer | CS50-E | Harvard Extension School

Overlayer is a Python tool to visualize and compare data over time. Overlayer has a simple interface and no web functionality. The focus is on wrangling the data correctly, plotting multiple series, allowing the user to specify how series are aligned, handling missing values, and handling bad input.

Following prompts in the terminal, a user loads .csv data and selects a date range and columns to plot for each time series. Overlayer outputs a plot of the data using the same axes for all time series; each line on the plot is a separate time series as defined by the user, and each line is aligned with others based on user input.

Overlayer can plot different things over the same timeframe;
Overlayer can plot the same things over different timeframes;
Overlayer can plot series of differing lengths;
Overlayer can plot different variables from the same file;
Overlayer can plot variables from different files;
Overlayer can normalize the plot of variables that do not share the same y-axis;
Overlayer can drop missing values for variables that do not have daily observations.

Overlayer can also create and add to datasets.

Overlayer can be used with any series of date and numeric value pairs, including personal health data, historical weather or financial data, and scientific data. Overlayer is intended for people [who like to look for patterns](https://pmc.ncbi.nlm.nih.gov/articles/PMC4141622/). Time-series overlay functionality is not available in Apple Numbers and is not user-friendly in Excel. Ultimately, Overlayer is intended for my personal use.

## Video

[https://youtu.be/P5c9KxeFCwg](https://youtu.be/P5c9KxeFCwg)

## Requirements

- This project runs in [cs50.dev](https://cs50.dev).
- Python 3 (pre-installed in cs50.dev).
- Third-party Python packages: `matplotlib` and `pandas` (see requirements.txt)

## Setup

Step-by-step instructions with every command exactly as it should be typed.

1. `cd` into project folder:
   ```bash
   cd final_project
   ```

2. Install packages:
   ```bash
   sudo apt update
   sudo apt install python3-pip -y
   /usr/bin/python3 -m pip install --user --break-system-packages -r requirements.txt
   ```

3. Verify the install:
   ```bash
   python3 -c "import pandas as pd; import matplotlib; print('pandas', pd.__version__);
   print('matplotlib', matplotlib.__version__)"
   ```

## Configuration

- Data files for demonstration are included in the `data/` folder that is part of this submission.

## Running

In the terminal:
```bash
python overlayer.py
```
The import takes a few moments. You will see an introduction. Follow the prompts in the terminal.

## Using

All activities can be accessed from the main menu. Start with
```bash
python overlayer.py
```
and follow the prompts.

For a general self-directed introduction to Overlayer, you should:
   1. Create a new dataset;

   2. Add data to it;

   3. Plot data:
      To plot, you need a dataset in .csv format.
      The file must contain (A)header rows, (B)dates and (C)values for observations on those dates,
      You can either:
         - use an existing .csv (upload your own, or one of the sample datasets included with the submission in data/), or
         - create a new .csv and enter data which can later be plotted.

**Recommended dataset**: smartwatch.csv contains dates, two other variables, and no missing values.
   - Test normalization plotting wrist temperature vs resting heart rate.
   - Test pin alignment plotting two different time series for the same variable.


See also: More things to note or try. ↓

## More things to note or try
- The 'plots/' folder contains sample plots (note: some of the sample plots changed after the video was recorded; I fixed a bug)
- The 'data/' folder contains sample datasets.
- Overlayer provides a list of .csv files available to load. Note test.txt is not included in the list.
- test_blank.csv contains only column headers and is ready to add data.
- test_empty.csv is empty and will test error handling for an empty dataset.
- test_golf.csv contains indices but no dates and will test error handling for date in wrong format.
- test_prefilled.csv was created with Overlayer. Trying to add the date 2026-12-03 will trigger a "this date already exists in the dataset" error.
- test_non-numeric.csv will test error handling for selecting a column with non-numeric values to plot.
- weather_ed.csv 2020-03-01 to 2020-08-11 contains blank values to test the warning message for missing y values.
- You can load a different dataset for each series. 2026 stock prices are in dija_2026, nasdaq_2026, and sp500_2026. Normalize and drop missing values for each series (or don't, to see the value in those options).

## GitHub Repository

[https://github.com/lmst38/cs50_final-project](https://github.com/lmst38/cs50_final-project)

### Commits

When I ran: `git log --since="last month" --pretty=format:'%h,%an,%ar,%s' > log.csv`
I got back: `You are in a repository managed by CS50. Git is disabled. See https://cs50.ly/git.`
PDFs of each page of my commit history for this project are in the 'commits' folder at the GitHub repository for this project.
