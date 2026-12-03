
# Lab 3
# Author: Marcelo Cruz 
# Program: Country Splitter
# Description: Read country_full.csv and create
# a separate CSV file for each region.

import csv
from pathlib import Path

print("Welcome to the Country Splitter Program!")

# Locate the original CSV file
folder = Path(__file__).resolve().parent
input_file = folder / "country_full.csv"

# Folder for the new CSV files
output_folder = folder / "regions"

try:
    # STEP 1: Read the CSV file
    with open(input_file, "r", newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)

        if not reader.fieldnames:
            raise ValueError("The CSV file is empty.")

        # Identify country and region columns
        columns = {
            name.strip().lower().replace(" ", "").replace("_", ""): name
            for name in reader.fieldnames
        }

        country_col = (
            columns.get("name")
            or columns.get("country")
            or columns.get("countryname")
        )

        region_col = (
            columns.get("region")
            or columns.get("regionname")
            or columns.get("continent")
        )

        if not country_col or not region_col:
            raise ValueError(
                f"Could not find country/region columns. "
                f"Available columns: {reader.fieldnames}"
            )

        # STEP 2: Organize countries by region
        regions = {}

        for row in reader:
            country = (row[country_col] or "").strip()
            region = (row[region_col] or "").strip()

            if country and region:
                if region not in regions:
                    regions[region] = []

                regions[region].append([country, region])

    # STEP 3: Create a folder for output files
    output_folder.mkdir(exist_ok=True)

    # STEP 4: Create one CSV file per region
    for region, countries in sorted(regions.items()):

        # Create a safe file name
        filename = "".join(
            char if char.isalnum() or char in " -_" else "_"
            for char in region
        )

        output_file = output_folder / f"{filename}.csv"

        # Write country information into the file
        with open(output_file, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)

            # Write column headers
            writer.writerow(["Country", "Region"])

            # Write each country's information
            writer.writerows(countries)

        print(f"Created {filename}.csv with {len(countries)} countries.")

    print("\nAll region files created successfully!")

# STEP 5: Handle possible errors
except FileNotFoundError:
    print("Error: country_full.csv was not found.")
    print("Make sure the CSV file is in the same folder as main.py.")

except PermissionError:
    print("Error: Permission denied when accessing a file.")

except (OSError, csv.Error, ValueError, UnicodeError) as error:
    print(f"An error occurred: {error}")
