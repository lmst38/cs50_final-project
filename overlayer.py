# Overlayer: a time-series visualization tool

"""
After any CS50update do the following:
Install pip itself via the system package manager:
Bashsudo apt update
sudo apt install python3-pip -y
Install pandas and matplotlib, overriding the protection:
Bash/usr/bin/python3 -m pip install --user --break-system-packages pandas matplotlib
Verify it worked:
Bashpython3 -c "import pandas as pd; import matplotlib; print('pandas', pd.__version__); print('matplotlib', matplotlib.__version__)"
Also install:
pip install keyboard
"""

import pandas as pd
import matplotlib.pyplot as plt
import time  # for time.sleep
import os  # for printing file paths
import sys  # for exit

# Set style
plt.style.use('bmh')

# Set constants
PAUSE = 1  # for time.sleep
THRESHOLD = 0.05  # for missing y values
ADD_ROWS = 10
ADD_SERIES = 5


# Functions:

def load_csv(allow_empty=False):
    while True:  # continue looping until it returns a good df
        # Make a list of available datasets
        time.sleep(PAUSE)
        csv_files = []
        for filename in os.listdir("data"):
            if filename.endswith(".csv"):
                csv_files.append(filename)

        if not csv_files:
            print("No .csv files found in the data folder. Please upload to the data folder and try again.")
        else:
            time.sleep(PAUSE)
            print("Datasets available:")
            count = 1
            # file 1 is csv_files[0]
            for filename in os.listdir("data"):
                if filename.endswith(".csv"):
                    print(f"{count} {filename}")
                    count += 1

        # Get CSV file
        while True:
            time.sleep(PAUSE)
            input_choice = input(f"Enter the number of the dataset to load: ").strip()
            # if input is a number between 1 and the length of the list, store the filename
            # NB: isdigit is for strings, convert to int after
            if input_choice.isdigit() and 1 <= int(input_choice) <= len(csv_files):
                input_filename = csv_files[int(input_choice) - 1]  # -1 bc csvfiles[] starts at 0
                break
            else:
                print("Invalid number. Please try again.")

        # Load from CSV
        # adapted AI code (this block): prevent crashes when trying to work with .csv files are empty or headers-only
        # Prevent crashes from empty files
        try:
            df = pd.read_csv(f"data/{input_filename}")
        except pd.errors.EmptyDataError:
            print("The file is empty or has no columns. Please choose a different file.")
            continue
        # Prevent crashes from files with only headers
        if df.empty or len(df.columns) == 0:
            if allow_empty:
                print(f"File loaded (headers only): {input_filename}")
                return (df, input_filename)
            else:
                print("That file is empty or has no columns. Please choose a different file.")
                continue
        else:
            time.sleep(PAUSE)
            print(f"File loaded: {input_filename}")
            return (df, input_filename)


def quit():
    sys.exit("Thanks for using Overlayer.")


def enter_data():
    print("Currently, data entry is limited to adding new date:value pairs.")

    time.sleep(PAUSE)
    input_enter = input(
        "Choose from (A) Add to an existing dataset or (N) create a New dataset: ").strip()

    while input_enter.lower() not in ('a', 'n'):
        print("Invalid input.")
        input_enter = input(
            "Choose from (A) Add to an existing dataset or (N) create a New dataset: ")
    if input_enter.lower() == 'n':
        enter_data_new()
        return  # explicitly go back to main menu
    elif input_enter.lower() == 'a':
        enter_data_existing()
        return  # explicitly go back to main menu when finished


def enter_data_existing():

    # Load the csv file with a separate function
    print("Loading: Add to an existing dataset . . .")
    df, input_filename = load_csv(allow_empty=True)  # returns a dataframe but allows headers-only
    time.sleep(PAUSE)
    print(f"You can add up to {ADD_ROWS} new rows of data at a time to this dataset.")
    num_rows = 0  # initialize row counter outside of the loop
    new_df = pd.DataFrame()  # initialize the temporary dataframe outside of the loop

    # Make a list of available columns
    columns = []
    for column in df.columns:
        columns.append(column)
    if not columns:
        print("Empty dataset. Please create a new dataset.")
        time.sleep(PAUSE)
        enter_data()
    else:
        time.sleep(PAUSE)
        print("Columns available:")
        count = 1
        # column 1 is columns[0]
        time.sleep(PAUSE)
        for column in columns:
            print(f"{count} {column}")
            count += 1

    # Get date column
    while True:  # loop until get valid input
        time.sleep(PAUSE)
        input_choice = input(
            f"Enter the number of the column that contains the dates for this dataset: ").strip()
        # if input is a number between 1 and the length of the list, store the column name
        # NB: isdigit is for strings, convert to int after
        if input_choice.isdigit() and 1 <= int(input_choice) <= len(columns):
            input_date = columns[int(input_choice) - 1]  # -1 bc csvfiles[] starts at 0
            print(f"You selected: '{input_date}'")
            break
        else:
            print("Invalid number. Please try again.")

    # Get value column
    while True:
        time.sleep(PAUSE)
        # strip out whitespace
        input_choice = input(
            f"Enter the number of the column that will contain the new value(s): ").strip()
        # if input is a number between 1 and the length of the list, store the column name
        # NB: isdigit is for strings, convert to int after
        if input_choice.isdigit() and 1 <= int(input_choice) <= len(columns):
            input_col = columns[int(input_choice) - 1]  # -1 bc csvfiles[] starts at 0
            print(f"You selected: '{input_col}'")
            break
        else:
            print("Invalid number. Please try again.")

    # FOR EACH ROW OF NEW DATA, row[i]
    while num_rows < ADD_ROWS:
        input_another = None  # reset inside of the loop

        # Print row number
        time.sleep(PAUSE)
        print(f"New Row {num_rows+1}: ")
        time.sleep(PAUSE)

        # Get date
        print("Overlayer requires a date for each observation.")
        while True:
            time.sleep(PAUSE)
            input_new_date = input(
                f"Enter a unique date for New Row {num_rows+1}. Use format YYYY-MM-DD. Or press Enter/Return to use current date/time (UTC): ").strip()
            if not input_new_date:
                input_new_date = pd.Timestamp.now()
            try:
                input_new_date = pd.to_datetime(input_new_date, format='%Y-%m-%d')
            except ValueError:
                print("Date is not correct format. Please try again.")
                continue  # goes directly back into the loop
            # What if date is existing in dataset? Generate error and do not add.
            # Get set of existing dates to compare to
            df[input_date] = pd.to_datetime(df[input_date])  # convert column to datetime
            # .dt is necessary to produce a series of dates
            existing_dates = set(df[input_date].dt.date)
            # Also compare to newly-added dates in new_df
            if not new_df.empty:
                existing_dates.update(new_df[input_date].dt.date)
            # if there is a match the new date --> error
            if input_new_date.date() in existing_dates:
                print("Date already exists in dataset. Please try again.")
                continue
            else:
                print(f"New Row {num_rows+1} date set to: {input_new_date.date()}")
                break

        # Get value
        time.sleep(PAUSE)
        # strip out whitespace
        input_value = float(
            input(f"Enter a value for column '{input_col}' to add data to New Row {num_rows+1}: ").strip())

        # Append date:value to new_row, then append new_row to new_df?
        new_row = {input_date: input_new_date, input_col: input_value}
        new_df = pd.concat([new_df, pd.DataFrame([new_row])], ignore_index=True)

        print("Summary of new rows:")
        # .to_string() skips printing 0-based indices
        print(new_df[[input_date, input_col]].to_string(index=False))

        # Increment the counter
        if new_row:
            num_rows += 1

        time.sleep(PAUSE)
        input_another = input("Do you want to add another row to this dataset? (y/n): ").strip()

        while input_another.lower() not in ('y', 'n'):
            print("Invalid input.")
            time.sleep(PAUSE)
            input_another = input("Do you want to add another row to this dataset? (y/n): ")
        if input_another.lower() == 'y':
            continue  # loop back to add another date:value pair
        if input_another.lower() == 'n':
            time.sleep(PAUSE)
            print("The following values will be added:")
            print(new_df[[input_date, input_col]].to_string(index=False))

            # Append new_df to df
            df = pd.concat([new_df, df], ignore_index=True)
            # Sort df
            df = df.sort_values(by=input_date, ascending=True)
            # Save csv
            df.to_csv(f"data/{input_filename}", index=False)
            time.sleep(PAUSE)
            print(f"Saved file as 'data/{input_filename}'.")
            time.sleep(PAUSE+PAUSE+PAUSE)
            return  # returns to enter_data() right after the call to enter_data_existing


def enter_data_new():
    time.sleep(PAUSE)

    # Get new filename
    while True:
        time.sleep(PAUSE)
        input_new_file = input(
            f"Enter a new filename, or press Enter/Return to accept the default name. Overlayer will add a timestamp to make it unique: ").strip()
        if not input_new_file:
            input_new_file = "overlayer_" + pd.Timestamp.now().strftime("%Y%m%d-%H%M%S")
        else:
            input_new_file = input_new_file + pd.Timestamp.now().strftime("%Y%m%d-%H%M%S")
        print(f"Filename set to: {input_new_file}.")

        # Check if filename already exists
        time.sleep(PAUSE)
        csv_files = []
        for filename in os.listdir("data"):
            if filename.endswith(".csv"):
                csv_files.append(filename)
        if input_new_file in csv_files:
            print(f"Filename '{input_new_file}' already used. Please try again.")
        else:
            break

    # Get column names
    time.sleep(PAUSE)
    input_col_1 = input(
        f"Enter text for date column name, or press Enter/Return to accept the default name: ")
    if not input_col_1:
        input_col_1 = "Date"
    print(f"Column 1 set to: {input_col_1}.")
    time.sleep(PAUSE)
    while True:
        input_col_2 = input(f"Enter text for column 2 name: ")
        if not input_col_2:
            print("Column 2 name cannot be blank. Please try again.")
            continue
        else:
            print(f"Column 2 set to: {input_col_2}.")
            break

    # Append to new df
    new_df = pd.DataFrame(columns=[input_col_1, input_col_2])  # initialize the temporary dataframe

    # Save csv
    new_df.to_csv(f"data/{input_new_file}.csv", index=False)
    time.sleep(PAUSE)
    print(f"Saved file as 'data/{input_new_file}.csv'.")

    # Branch
    time.sleep(PAUSE+PAUSE+PAUSE)
    input_new_file = input("What do you want to do now? Main menu (M) or Add data (A): ").strip()
    while input_new_file.lower() not in ('m', 'a', 'q'):
        print("Invalid input.")
        input_new_file = input(
            "What do you want to do now? Main menu (M), Add data (A), or Quit (Q): ")
    if input_new_file.lower() == 'm':
        return
    elif input_new_file.lower() == 'a':
        enter_data_existing()
    elif input_new_file.lower() == 'q':
        quit()


def plot_data():
    print("Loading: Plot . . .")

    while True:
        time.sleep(PAUSE)
        input_series = (input(
            f"You can plot up to {ADD_SERIES} overlaid time series. Enter how many (1-{ADD_SERIES}) series to plot: ").strip())
        if input_series.isdigit() and 1 <= int(input_series) <= ADD_SERIES:
            input_series = int(input_series)
            break
        else:
            print("Invalid input.")
            continue

    # Create data storage list series[]
    series = []

    # AI code to prevent matplotlib from replotting series from previous sessions
    # Clear the plot and start fresh
    plt.clf()
    plt.figure()

    # Get global normalization instruction
    time.sleep(PAUSE)
    print("Some series may look distorted when units differ. Normalization fixes this, while preserving the shape of the plotted lines for comparison.")
    input_norm = input("Do you want to normalize the plot? (y/n): ").strip()
    norm = 0
    norm = 1
    while input_norm.lower() not in ('y', 'n'):
        print("Invalid input.")
        time.sleep(PAUSE)
        input_norm = input("Do you want to normalize the plot? (y/n): ").strip()
    if input_norm.lower() == 'y':
        norm = 1
        time.sleep(PAUSE)
        print("Series will be normalized.")
    if input_norm.lower() == 'n':
        norm = 0
        time.sleep(PAUSE)
        print("Series will not be normalized.")

    # FOR EACH SERIES, series[n]
    for i in range(input_series):

        # create a dict for Series[i]
        # NB: append adds at the next available index --> equates to i on each iteration through the loop
        series.append({})
        # compare to series[i].append({}) - this is a new dict on the end of the series[i] list

        # Print series number
        time.sleep(PAUSE)
        print(f"Series {i+1}: ")

        # Load the csv file with a separate function
        time.sleep(PAUSE)
        print(f"Load dataset for Series {i+1} . . .")
        df, input_filename = load_csv()  # returns a dataframe

        # Get columns to plot
        # Make a list of available columns
        columns = []
        for column in df.columns:
            columns.append(column)
        if not columns:
            print("Empty dataset. Please upload a new dataset to the data folder and try again.")
        else:
            time.sleep(PAUSE)
            print("Columns available:")
            count = 1
            # column 1 is columns[0]
            time.sleep(PAUSE)
            for column in columns:
                print(f"{count} {column}")
                count += 1

        # Get column input: dates (x)
        while True:  # loop until get valid input
            time.sleep(PAUSE)
            input_choice = input(
                f"Enter the number of the column that contains the dates for Series {i+1}: ").strip()
            # if input is a number between 1 and the length of the list, store the column name
            # NB: isdigit is for strings, convert to int after
            if input_choice.isdigit() and 1 <= int(input_choice) <= len(columns):
                input_x = columns[int(input_choice) - 1]  # -1 bc csvfiles[] starts at 0
                print(f"You selected: '{input_x}'")
                break
            else:
                print("Invalid number. Please try again.")

        # Convert to datetime ('Date' may be a string; also verifies correct format)
        try:
            df[input_x] = pd.to_datetime(df[input_x], format='%Y-%m-%d')
        except ValueError:
            time.sleep(PAUSE)
            print("Date column is not correct format (YYYY-MM-DD, MM/DD/YYYY, or Month DD YYYY). Verify .csv date format and try again.")
            quit()

        # Test date format (this will only run on datetime, not string)
        try:
            df.loc[1, 'Date'].day_name()
            time.sleep(PAUSE)
            print(f"'{input_x}' is correctly formatted.")
        except (AttributeError):
            time.sleep(PAUSE)
            print("Date is not correct format (YYYY-MM-DD, MM/DD/YYYY, or Month DD YYYY). Verify .csv date format and try again.")
            quit()

        # Sort the dataframe by date
        df = df.sort_values(by=input_x).reset_index(drop=True)

        # View earliest and latest dates
        # NB: .date() strips off the timestamp 00:00:00
        time.sleep(PAUSE)
        print("Earliest and latest dates in the series:")
        print(df[input_x].min().date())
        print(df[input_x].max().date())

        # Get range for x
        # Start date:
        while True:
            time.sleep(PAUSE)
            input_choice = input(
                f"Enter start date for Series {i+1}. Use format YYYY-MM-DD: ").strip()
            try:
                input_start = pd.to_datetime(input_choice, format='%Y-%m-%d')
            except ValueError:
                print("Date is not correct format. Please try again.")
                continue  # goes directly back into the loop
            if df[input_x].min() <= input_start < df[input_x].max():
                print(f"Start date set to: {input_start.date()}")
                break
            else:
                print(f"{input_start.date()} is out of range. Please try again.")

        # End date:
        while True:
            time.sleep(PAUSE)
            input_choice = input(
                f"Enter end date for Series {i+1}. Use format YYYY-MM-DD: ").strip()
            try:
                input_end = pd.to_datetime(input_choice, format='%Y-%m-%d')
            except ValueError:
                print("Date is not correct format. Please try again.")
                continue  # goes directly back into the loop
            if input_start < input_end <= df[input_x].max():
                print(f"End date set to: {input_end.date()}")
                break
            else:
                if input_end > df[input_x].max():
                    print(f"{input_end.date()} is out of range. Please try again.")
                elif input_start >= input_end:
                    print(
                        f"{input_end.date()} must be after start date ({input_start.date()}). Please try again.")
                else:
                    print("Please try again.")

        # Get date to pin alignment
        time.sleep(PAUSE)
        print(
            f"By default, series align on their respective start dates. To 'pin' the alignment of Series {i+1} on a date other than the start date,")
        while True:
            time.sleep(PAUSE)
            input_pin_date = input(
                "enter it now (use format YYYY-MM-DD), or press Enter/Return to accept the default start-date alignment: ").strip()
            if not input_pin_date:
                input_pin_date = input_start
            try:
                input_pin_date = pd.to_datetime(input_pin_date, format='%Y-%m-%d')
            except ValueError:
                print("Date is not correct format. Please try again.")
                continue  # goes directly back into the loop
            if df[input_x].min() <= input_pin_date <= df[input_x].max():
                print(f"Series {i+1} pin for alignment set to: {input_pin_date.date()}.")
                break
            else:
                print(f"{input_pin_date.date()} is out of range. Please try again.")

        # Get column input: values (y)
        while True:
            time.sleep(PAUSE)
            # strip out whitespace
            input_choice = input(
                f"Enter the number of another column that contains observed values to plot for Series {i+1}: ").strip()
            # if input is a number between 1 and the length of the list, store the column name
            # NB: isdigit is for strings, convert to int after
            if input_choice.isdigit() and 1 <= int(input_choice) <= len(columns):
                input_y = columns[int(input_choice) - 1]  # -1 bc csvfiles[] starts at 0
                # Verify column is numeric or can be converted
                try:
                    pd.to_numeric(df[input_y])
                    print(f"You selected: '{input_y}'")
                    break
                except ValueError:
                    print(f"'{input_y}' must be numeric for plotting. Please try again.")
                    continue
            else:
                print("Invalid number. Please try again.")

        # Get series label
        time.sleep(PAUSE)
        input_label = input(
            f"Enter text to label Series {i+1}, or press Enter/Return to accept the default name: ")
        if not input_label:
            # strftime turns dates into strs
            input_label = input_y + " " + \
                input_start.strftime("%Y-%m-%d") + " to " + input_end.strftime("%Y-%m-%d")
        print(f"Series {i+1} label set to: {input_label}.")
        time.sleep(PAUSE)

        # Filter data
        # Get dates to plot for user-specified date range
        # NB: filtered is a mask, not a standalone dataframe
        filtered = (df[input_x] >= input_start) & (df[input_x] <= input_end)
        # filtered is a mask; make a new dataframe
        filtered_df = df.loc[filtered]

        # Handle missing values and store data

        # series[] is a list of dicts, one dict per time series; x is a key, the value associated with it is an entire list (x:[x_values])
        # series[] takes up to 5 dicts (5 time series)

        # Get set of existing dates to compare to
        existing_dates = set(filtered_df[input_x])
        # Add dict x{} containing the full user-specified date range for x
        series[i]["x"] = pd.date_range(input_start, input_end, freq="D")
        # Add dict for y
        series[i]["y"] = []
        # Append y data based on whether there is a match to an observed x (date) not
        # for each date in the user-specified range
        for date in series[i]["x"]:  # traverse the full list of dates
            # if there is a match to a real x, append its input_y value to y
            if date in existing_dates:
                # look in filtered_df for the matching row
                for k in range(len(filtered_df)):
                    # scan filtered_df for the matching row
                    if filtered_df[input_x].iloc[k] == date:
                        # append observed y at k to series[i]["y"]
                        series[i]["y"].append(filtered_df[input_y].iloc[k])
                        break
            else:
                # if no match to a real x, append null y to to series[i]["y"]
                series[i]["y"].append(None)

        # Warn if missing y values
        missing = sum(1 for val in series[i]["y"] if val is None)
        total = len(series[i]["y"])
        if total > 0 and missing / total > THRESHOLD:
            time.sleep(PAUSE)
            print(f"Warning: {missing} of {total} values are missing for this series.")
            time.sleep(PAUSE)
            input_continue = input(
                "Do you want to continue (C) or drop all missing values (D)? ").strip()
            while input_continue.lower() not in ('c', 'd'):
                print("Invalid input.")
                input_continue = input(
                    "Do you want to continue (C) or drop all missing values (D)? ").strip()
            # Drop (store the data again and do not append None)
            if input_continue.lower() == 'd':
                new_x = []
                new_y = []
                for row in range(len(series[i]["y"])):
                    if series[i]["y"][row] is not None:
                        new_x.append(series[i]["x"][row])
                        new_y.append(series[i]["y"][row])
                series[i]["x"] = new_x
                series[i]["y"] = new_y
                print(f"Dropping missing values from Series {i+1}.")
            # Continue
            else:
                time.sleep(PAUSE)
                print("Missing values will appear as gaps in the plot.")

        # AI code (this block and deletion block after the loop) to mark empty series for deletion without disrupting the loop iteration
        # Mark empty series for deletion
        if len(series[i]["x"]) == 0:
            print(f"Series {i+1} has no data left after dropping missing values.")
            series[i]["delete"] = True
            continue

        # Get pin location: index of the row where series[i]["dates"] == input_pin_date
        # series[i]["x"] is either the original DatetimeIndex or the shorter list
        # isinstance() differentiates whether the date is from the original list or the new list
        # NB: this is 0-based, index value will be 1-based
        offset = 0
        if input_pin_date != input_start:
            if isinstance(series[i]["x"], pd.DatetimeIndex):
                pin_location = series[i]["x"].get_loc(input_pin_date)
            else:
                pin_location = series[i]["x"].index(input_pin_date)  # plain list
            offset = pin_location

        # Create new index for filtered date range
        # Start-date alignment index
        series[i]["index"] = list(range(1, len(series[i]["x"]) + 1))

        # Pinned-date alignment shifts the index
        # NB: the start-date index starts with 1; the pinned-alignment index is pinned at 0
        new_index = []
        for index in series[i]["index"]:
            new_index.append(index - offset)
        series[i]["index"] = new_index

        # Swap the "index" list with "x", storing "x" now as "dates"
        series[i]["dates"] = []
        series[i]["dates"] = series[i]["x"]
        series[i]["x"] = series[i]["index"]
        del series[i]["index"]

        # Normalize for each series if global normalization instruction = yes
        if norm == 1:
            valid = [v for v in series[i]["y"] if v is not None]
            if valid and max(valid) != min(valid):  # no division by 0
                v_min = min(valid)
                v_max = max(valid)
                scale = v_max - v_min
                new_y = []
                for v in series[i]["y"]:
                    if v is None:
                        new_y.append(None)
                    else:
                        new_y.append((v - v_min) / scale)
                series[i]["y"] = new_y

        # Add dict for label and assign it
        series[i]["label"] = []
        series[i]["label"] = input_label

        # Add dict for pin_date and assign it
        series[i]["pin_date"] = []
        series[i]["pin_date"] = input_pin_date

    # Finished message (runs outside loop)
    time.sleep(PAUSE)
    print(f"You selected {len(series)} series. Next: specify plotting details . . .")


# PLOT

    # Remove empty series marked for deletion
    kept = []
    for s in series:
        if not s.get("delete"):
            kept.append(s)
            series = kept

    # Get plot title
    time.sleep(PAUSE)
    input_title = input(
        f"Enter text for title of plot, or press Enter/Return to accept the default name: ")
    if not input_title:
        input_title = "Overlayer plot of " + str(len(series)) + " series"
    print(f"Title set to: {input_title}.")

    # Get alignment label
    time.sleep(PAUSE)
    input_pin_label = input(
        f"Enter text for the location on the x-axis where all of your series are pinned, or press Enter/Return to accept the default name: ")
    if not input_pin_label:  # if user wants the default
        input_pin_label = "pin"
    print(f"Alignment-date label set to: {input_pin_label}.")

    # Get plot filename
    time.sleep(PAUSE)
    input_file = input(
        f"Enter filename to save the plot, or press Enter/Return to accept the default name. Overlayer will add a timestamp to make it unique: ").strip()
    if not input_file:
        input_file = "overlayer_" + pd.Timestamp.now().strftime("%Y%m%d-%H%M%S")
    else:
        input_file = input_file + pd.Timestamp.now().strftime("%Y%m%d-%H%M%S")
    print(f"Filename set to: {input_file}.")

    # Get range of xticks: compute the overall min and max of all the min/max x index values
    # Set different xtick for alignment pin
    min_x = min(min(s["x"]) for s in series)
    max_x = max(max(s["x"]) for s in series)
    # Get proportional number of ticks
    step = max(1, round((max_x - min_x) / 15))
    ticks = list(range(min_x, max_x + 1, step))
    # Explicitly include 0 (pin)
    if min_x <= 0 <= max_x and 0 not in ticks:
        ticks.append(0)
        ticks.sort()
    labels = []
    for tick in ticks:
        if tick == 0:
            labels.append(input_pin_label)
        else:
            labels.append(str(tick))
    # adapted AI code (above xticks block): set ticks with flexible number and positions but force the tick at [0]

    for s in series:
        plt.plot(s["x"], s["y"], label=s["label"])
    plt.title(f"{input_title}")
    plt.xlabel("Day of Series")
    plt.xticks(ticks, labels, rotation="vertical")

    if norm == 1:
        plt.legend(loc="best", title="Normalized series")
    else:
        plt.legend(loc="best")

    plt.savefig(f"plots/{input_file}.png", dpi=300, bbox_inches="tight")

    print(
        f"To view your file, open the plots folder and click on {input_file}.png. Or to save your file, right click and select Download.")


def main():

    # INTRO
    lines = ["Overlayer is a time-series visualization tool built in Python.",
             "This version of Overlayer requires: ",
             "    a dataset in .csv format, ",
             "    which contains (A)header rows, (B)dates, and (C)values for observations on those dates,",
             "    with date formatted as YYYY-MM-DD, MM/DD/YYYY, or Month DD YYYY,",
             "    and only one observation per day.",
             "Datasets should be uploaded to the /data folder.",
             ]
    width = max(map(len, lines))
    print("+" + "-" * (width + 2) + "+")
    for line in lines:
        print("| " + line.ljust(width) + " |")
    print("+" + "_" * (width + 2) + "+")

    # Branches: each branch gets a function
    while True:  # when function finishes, come back to here and re-prompt
        time.sleep(PAUSE)
        # strip out whitespace on all inputs
        input_branch = input(
            "What would you like to do, Enter data (E), Plot data (P), or Quit (Q)? ").strip()
        while input_branch.lower() not in ('e', 'p', 'q'):
            print("Invalid input.")
            input_branch = input("Choose from: Enter data (E), Plot data (P), or Quit (Q).")
        if input_branch.lower() == 'e':
            enter_data()
        elif input_branch.lower() == 'p':
            plot_data()
        elif input_branch.lower() == 'q':
            quit()


if __name__ == "__main__":
    main()
