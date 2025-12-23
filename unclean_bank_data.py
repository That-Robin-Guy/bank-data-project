import csv
import random
import os
from datetime import datetime, timedelta
import pandas as pd

os.chdir(r"c:\Robins Projects\Data\Bank Data")
print("Saving file to:", os.getcwd())

stores = [
    "Walmart Supercenter", "Target", "Publix", "Anytime Fitness", "Starbucks", "Chevron", "Shell",
    "Amazon.com", "Best Buy", "Taco Bell", "Apple Plan", "Apartment Rent", "Alabama Power", "MAWWS", 
    "Netflix", "Final Fantasy Online Subscription", "Playstation", "HBO Max", "Income"
    ]

# 
typo_variants = {
    "Walmart Supercenter": ["WalMart SuperCenter", "Walmart", "WALMART SUPERCENTER", "  wALMART Supercenter", "Walmart Supercenter  "],
    "Target": ["Target", "Target Corp.", "TARGET", "  Target", "Target  ", "TarGET CORP"],
    "Publix": ["Publix Corp.", "PUBLIX", "  pUBLIX", "Publix  ", "  Publix"],
    "Anytime Fitness": ["anytime fitnesss", "Any Time Fit ness", "Any-time Fitness", "anyTIME FITNESS"],
    "Starbucks": ["STARBUCKS", "Starbuks", "Starbucks  ", "  Starbucks"],
    "Amazon.com": ["Amazon . com", "AMZON.COM", "Amazon", "  Amazon.com", "Amazon.com  "],
    "Best Buy": ["best Buy", "  Best Buy", "best buy", "BBuy", "B.Buy"],
    "Taco Bell": ["Taco Bell", "Tacos", "Taco.Bell", "tacos" "  Taco Bell", "Taco Bell  "],
    "Apple Plan": ["apple pay", "Apple Payment Plan", "apple Family plan", "Apple Plan  "],
    "Apartment Rent": ["Apartment Rent", "Apt", "Rent Payment", "rent", "  Rent"],
    "Alabama Power": ["AL Power", "alabama power", "AL PWR", "  Alabama Power"], 
    "MAWWS": ["mawws", "mawss", "Mawws", "mAwwS"],
    "Netflix": ["  Netflix", "Netflix  ", "net flix", " netflix"],
    "Final Fantasy Online Subscription": ["FFXIV Online", "Final fan" "Final Fantasy 14", "  Final Fantasy Online", "Final Fantasy Online  "],
    "Playstation": ["Playstation Sub", "playstation sub", "Play Station"],
    "HBO Max": ["hbo", "HBO   Max", "  Hbo Max", "Hbo Max", "H B O"]
}

def random_typo(store):
# A Variant has a 50% chance to occur.
    if store in typo_variants and random.random() < 0.2:
        return random.choice(typo_variants[store])
    return store

def random_date(start_date, num_days):
    date = start_date + timedelta(days = random.randint(0, num_days))
    format = [
        "%Y-%m-%d",
        "%m/%d/%Y",
        "%m-%d-%y",
        "%b %d %Y",
        "%Y/%m/%d"
    ]
    return datetime.strftime(date, random.choice(format))

# Generate a random amount
def random_amount(store):
    if store == "Income":
        return round(random.uniform(850, 1550), 2)
    else:
        return round(random.uniform(-3, -120), 2)

 # Change a percentage of mounts to look messy.
def messy_amount(amount):
    s = str(amount)
    options = [
        s,
        f" {s} ",
        f'"{s}"',
        s.replace(".", " . "), 
        s if random.random() < 0.85 else "N/A"
    ]  
    return random.choice(options)

def maybe_blank(value):
    return "" if random.random() < 0.05 else value

# The following generates a CSV file of messy data.
def generate_messy_csv(filename = "transactions_unclean.csv", days = 60, rows = 80 ):
    headers = [" Date ", " Description ", " Amount "]
   
    start_date = datetime.now() - timedelta(days=days)

 

    data_rows = []

    for _ in range(rows):
        
        store = random.choice(stores)
        messy_store = random_typo(store)
        amount = random_amount(store)
        messy_amt = messy_amount(amount)

        row = [
            maybe_blank(random_date(start_date, days)),
            maybe_blank(messy_store),
            maybe_blank(messy_amt)
        ]

        data_rows.append(row)

        # Create a duplicate row.
        if random.random() < 0.01:
            data_rows.append(row)

        # Create a blank row.
        if random.random() < 0.00005:
            data_rows.append(["", "", ""])

    # Write the output to the file.
    with open(filename, "w", newline="", encoding = "utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(data_rows)

    print(f"  Unclean Dataset Generated: {filename} !")

# Run Script
if __name__ == "__main__":
    generate_messy_csv()
