# DESIGN

## Overlayer: a time-series visualization tool built in Python

Laura Troyer | CS50-E | Harvard Extension School

## Overview

Main files and components:

- 'overlayer.py' - main program; run this to start Overlayer
- 'requirements.txt' — Python packages required
- 'data/' — sample datasets and where Overlayer saves datasets
- 'plots/' - sample plots and where Overlayer saves plots

Overlayer is organized around two main branches with two sub-branches:
- Enter data
   - Add data to an existing dataset
   - Create a new dataset
- Plot data

An option to quit is also available at certain branch points.

### Workflow

#### Add data to an existing dataset
- Choose a dataset from a list
- **Overlayer loads the dataset**
- Overlayer provides a list of columns in the dataset
   - Choose column name for dates
   - Choose column name for values to plot
- Enter a new date
   - Overlayer checks date format
   - Overlayer checks whether date is unique against existing dates in the dataset
- Enter a value
- **Overlayer appends the date:value pair to a new dataframe**
- Choose whether to add another new row of data (up to 10)
- **Overlayer concatenates the new dataframe and the original dataset**
- Overlayer sorts the dataset
- **Overlayer saves the file with the same filename**
- Additional error handling: invalid input (non-numeric input, not a letter or number in the list).

#### Create a new dataset
- Enter a new filename
- Overlayer verifies the filename does not already exist
- Enter column name for date column
- Enter column name for column 2
- Overlayer checks for blank input
- Overlayer appends the new column headers to a new dataframe
- **Overlayer appends the new dataframe to a new .csv file**
- **Overlayer saves the .csv with the user-specified filename**
- Option to go directly into data entry or go back to main menu

#### Plot data
- Enter number of series to plot (up to 5)
- Choose whether to normalize data on a 0-1.0 y-axis scale (helpful for comparing series with differing units)
- For each series:
- Choose a dataset from a list
- **Overlayer loads the dataset**
- Overlayer provides a list of columns in the dataset
   - Choose date column
   - Overlayer converts the column to datetime
   - Overlayer provides earliest and latest dates in the dataset
      - Enter start date for the series
      - Enter end date for the series
      - Enter date to pin alignment (or Overlayer will set alignment date to series start date by default)
      - Overlayer verifies dates are in range
   - Choose y values column
      - Overlayer verifies it is numeric
- Enter series label (or Overlayer will assign column name and date range by default)
- **Overlayer filters for the user-specified date range**
- Overlayer checks for missing y values
- **Overlayer drops missing y values if user selected yes**
- Overlayer assigns an index
- **Overlayer shifts the index for pinned alignment**
- **Overlayer normalizes y values if user selected yes**
- Overlayer stores the data in a list (series[]) of dicts
- Enter plot title (or Overlayer will assign one by default)
- Enter alignment-date x-axis label (or Overlayer will assign "pin" by default)
- Enter plot filename (or Overlayer will assign one)
   - Overlayer adds a timestamp to ensure the filename is unique
- **Overlayer plots the series**
- **Overlayer saves the plot**
- Additional error handling: invalid input, blank input, empty dataset

### Data storage structure

series[] is a list of dicts, one dict per time series; x is a key, the value associated with it is an entire list (x:[x_values])

series[] takes up to 5 dicts (5 time series)

     series[

        [0]

          {

          x:[value_1, value_2...value_n]

          y:[value_1, value_2...value_n]

          label:"label_text"

          }

        [1]

           {

           x:[value_1, value_2...value_n]

           y:[value_1, value_2...value_n]

           label:"label_text"

           }

          ...

        [4]

           {

           x:[value_1, value_2...value_n]

           y:[value_1, value_2...value_n]

           label:"label_text"

           }

            ]


## Key Design Decisions

### Decision 1: Error handling

It was evident early on that anticipating all of the edge cases and wrong ways you can do something was key to making the program work. Generally, they fell into three categories:

   Bad files (empty, headers-only, not .csv)

   Bad input:
      - wrong input
         - date not in range
         - letter not in list
      - no input
      - bad input beyond the user's control
         - dates that are not formatted correctly

   Bad choices (e.g. user asks to plot a column of non-numeric values)

- **What I chose:** Explicit error handling, block by block and prompt by prompt. Helpers: 1) pandas can convert a lot of different formats to datetime, but it is not magic. 2) No input ended up being a useful tool to make the prompt flow a little faster by assigning the default when the user presses Enter on the keyboard.

- **Alternatives considered:** Including guidelines in the prompts (e.g. "Do not enter a letter.", "Go to /data and find the name of a .csv file to type in.")

- **Why I chose this:** Loading the .csv file is critical for accessing the data. Date format is critical for calculating the date range and indices that underpin the alignment. Column choices and correct handling are critical for the user's experience. A program that runs if you enter things just-so is fragile and unprofessional.

- **Tradeoffs:** The more specialized each block gets in weeding out errors and fixing them, the less opportunity there is for streamlining the code with functions that handle errors for more than one input prompt or process.

### Decision 2: Day alignment

Aligning multiple series based on the date column is relatively simple. But I wanted the ability to align series based on a date that was 1) not the start date and 2) different from the others. Aligning based on the date column does not work in that case.

- **What I chose:** The index is a list of numbers equal to the length of the series that gets appended to the dataframe, replacing the x dict that previously held the actual dates. When alignment date is not the start date, an offset is calculated for each series, subtracted from the index, and the result is re-appended to the dataframe. When missing values are dropped, the index is also recalculated.

- **Alternatives considered:** Adding Year and DayOfYear columns. In my sample plots I used pandas functions to do this, but it only works well for year-based plots.

- **Why I chose this:** I wanted the ability to plot series that spanned dates in more than one year. I considered using Year to add a second layer of specificity to prevent DayOfYear from wrapping around on January 1, but that got fiddly and pointed to the need for an index. When time series are plotted, the important part is not the actual dates but where in the series a data point lies.

- **Tradeoffs:** If is it important to see actual dates in the plot, Overlayer is not the right tool.

### Decision 3: Missing values

I wanted to offer as much flexibility as possible in which datasets you can plot. A personal weather station might have only a few days missing; a list of closing stock prices will generate gaps every weekend when the market is closed. However, for some series it is important to maintain an x-axis that includes all days, even those with missing y-values.

- **What I chose:** Added an option to drop missing values.

- **Alternatives considered:** 1) Warn the user there will be gaps where there are missing values, but do not adjust the data. 2) Drop all missing values automatically.

- **Why I chose this:** Knowing where there are missing values is critical (see challenge #2 below). The user should not be expected to dig into the .csv to look at the data. Neither should it be assumed that missing values are not useful data points.

- **Tradeoffs:** Adding the option to drop missing values after I had written the code wrangling the data broke a lot of things. I removed an option to skip the series and go directly into the next series iteration because it was difficult to implement, but it would be a good refinement to add.

## A Challenge You Overcame

**Symptom:** Dropping missing values by deleting or popping the series disrupts the loop. Multiple lines that relied on series[i][x or y] triggered errors when they ran.
**Cause:** The errors pointed to lines of code that used series[i]. When series[i] is dropped, series[i]["x"] no longer exists. When series[0] gets deleted and the series[1] iteration is running, len(series) = 0.
**Fix:** Marked the series for deletion and moved the deletion out of the loop, after i and series[i]["x"] were no longer needed.


**Symptom:** Some plots were empty; some series were empty.
**Cause:** Plotted the same dataset over and over, changing one thing each time and tracking when it plotted correctly and when it didn't. Added print statements before and after filtering, appending to the series, and assigning indices. The print statements showed that the code worked as it should.
**Fix:** The cause was my error. The dataset had several months of missing values in mid-2020. I added a block of code to identify and warn about missing values.

## Looking Back

What would you do differently if you started over, and what would you add with more time?

- If I started over I would allow the user to specify a bulk set of inputs to automate plots that get generated over and over and/or automate the prompts, consolidating `input` prompts into one function that gets fed different parameters based on the workflow.

- With more time I would:
    - add an option to plot a moving average,
    - add the ability to plot series that are index-based rather than date-based,
    - add the ability to plot series that have multiple observations per day,
    - add the ability to go back and correct input,
    - add bulk data entry,
    - add data entry for multiple columns,
    - annotate max/min for normalized columns,
    - add a "quit at anytime" option,
    - add a DEMO option,
    - move the program out of cs50.dev.

## AI Disclosure

My goal for this project was to learn how to use the matplotlib and pandas packages in Python. In service of that goal, 99 percent of the code is my own, and the relatively-low level of complexity reflects that.

Tools used: search AI, chat AI.

I used AI in three ways :

- 1 To improve the quality of the design:
I fed it my plan and asked for improvements. I fed it my pseudocode and asked it to identify logic problems.

- 2 To improve efficiency:
I used it to look up code examples quickly (e.g. "Python: how to limit os.listdir("data") to a certain file type").

- 3 To improve functionality:
There were some things I didn't know how to do, or that I did incorrectly: adding flexible xticks to the plot, handling an empty .csv file crashing, dropping missing values.

### Representative Examples

**Example 1: To improve the quality of the design**

- **What I asked:** AI chat: "This is my script and pesudocode. Find flaws in my logic and areas for improvement."
- **What I got back:** Feedback on things I had covered and things that needed improvement. A long back-and-forth discussion about the best way to store the data in the context of what I wanted to do with it.
- **What I did with it:** The largest change was that I rejected my plan to use DayOfYear as the index for plotting. It would have made plotting difficult for series that extended into multiple calendar years.

**Example 2: To improve efficiency**

- **What I asked:** DuckDuckGo: 'Python, how to print files in a directory'
- **What I got back:**
`import os
for name in os.listdir("/path/to/directory"):
print(name)`
- **What I did with it:** Adapted it to use with my code. I did not cite uses like this in the code when similar information could be found in the documentation.

**Example 3: To improve functionality**

- **What I asked:** AI chat: "How to guard against opening a blank .csv? It crashes."
- **What I got back:**
`if df.empty or len(df.columns) == 0:
print("That file is empty or has no columns. Please choose a different file.")`
- **What I did with it:** Adapted it to my code, but then rejected it and re-prompted because it didn't work. That code protects against crashes from files that contain only headers but an empty file triggers an error immediately, before the if condition is checked. The solution was try/except, which I added to my code.

### Substantially AI-Generated Parts

No parts of the project are substantially AI-generated. I cited in the code (tagged: "AI code") a few pieces that I copy-pasted or adapted.

