from datetime import datetime
import pandas as pd
import os

os.chdir(r"c:\Robins Projects\Data\Bank Data")
print("Saving file to:", os.getcwd())


def clean_dates(date_string):
    # Attempts to parse the messy date string using several known formats.
    # Returns a clean date string formatted as YYYY-MM-DD.
    # Returns None if the date cannot be parsed.
    if pd.isna(date_string) or date_string == "":
        return None
     
    formats = [
        "%Y-%m-%d",
        "%m/%d/%Y",
        "%m-%d-%Y",
        "%d-%m-%Y",
        "%B %d, %Y",
        "%b %d, %Y"
    ]

    for format in formats:
        try:
            parsed = datetime.strptime(date_string, format)
            return parsed.strftime("%Y-%m-%d")
        except ValueError:
            pass

    return None # Because no format matched.

def clean_amount(amount_string):
    # Turns messy string amounts into floats.
     if pd.isna(amount_string) or amount_string in ["", "N/A"]:
        return None
     
     # Removes quotes and spaces.
     cleaned = str(amount_string).replace('"', '').strip()
     cleaned = cleaned.replace(" . ", ".")
    
     try:
        return float(cleaned)
     except ValueError:
         return None
     
def clean_description(desc):
    if pd.isna(desc) or desc.strip() == "":
        return None
    return desc.strip().title()

def main():
    print("Loading messy CSV....")
    df = pd.read_csv("transactions_unclean.csv")

    # Clean each column by using functions above.
    print("Cleaning dates....")
    df[" Date "] = df[" Date "].apply(clean_dates)

    print("Cleaning amounts....")
    df[" Amount "] = df[" Amount "].apply(clean_amount)

    print("Cleaning descriptions....")
    df[" Description "] = df[" Description "].apply(clean_description)

    # Remove any missing rows.
    df = df.dropna(subset = [" Date ", " Description ", " Amount "])

    # Sort by date.
    df = df.sort_values(" Date ")

    print("Saving clean CSV....")
    df.to_csv("transactions_cleaned.csv", index = False)
    
    print("Done! Created CSV File transactions_cleaned.csv !")

if __name__ == "__main__":
    main()