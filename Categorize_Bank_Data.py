
import pandas as pd
import os

os.chdir(r"c:\Robins Projects\Data\Bank Data")
print("Saving file to:", os.getcwd())

categories = {
    "Groceries": ["Walmart", "Publix", "Target"], 
     "Gas": ["Chevron", "Shell"],
    "Food & Dining": ["Taco Bell", "Starbucks"],
    "Entertainment": ["Netflix", "HBO Max", "Playstation"],
    "Utilities": ["Alabama Power", "MAWWS"],
    "Rent": ["Apartment Rent"],
    "Shopping": ["Amazon.com", "Best Buy"],
    "Income": ["Income"]
}

def categorize_store(store):
    store_lower = store.lower()
    for category, keywords in categories.items():
        for word in keywords:
            if word.lower() in store_lower:
                return category
    return "Other"

def categorize_bank_data(
        input_file = "transactions_cleaned.csv",
        categorized_output = "categorized_data.csv",
        summary_output = "summarized_data.csv"
        ):
    
    # Load the clean data.
    df = pd.read_csv(input_file)

    # Assign Categories.
    df["Category"] = df[" Description "].apply(categorize_store)
  
    # Save fully categorized transaction file.
    df.to_csv(categorized_output, index = False)
    print(f" Categorized transactions saved to {categorized_output}.")

    # Build Summary.
    summary_table = (
        df.groupby("Category")[" Amount "].agg(
            Total_Spent = "sum",
            Num_Transactions = "count", 
            Average_Transactions = "mean"
        )
    )

    # Rounding Average Transactions to two decimal places.
    summary_table["Average_Transactions"] = summary_table["Average_Transactions"].round(2)

    # Add percent of total spending(ignoring income for the percentage).
    total_spending = summary_table[summary_table["Total_Spent"] < 0]["Total_Spent"].sum()
    
    summary_table["Percentage_of_Total"] = (
        summary_table["Total_Spent"] / total_spending * 100
    )

    # Rounding Percentage of Total to 0 decimal places.
    summary_table["Percentage_of_Total"] = summary_table["Percentage_of_Total"].round(0)


    # Sort by largest spending category.
    summary_table = summary_table.sort_values("Total_Spent")

    # Save to CSV
    summary_table.to_csv("summary_table.csv")
    print("Full Summary saved to summary_table.csv")

    #summary = df.groupby("Category")[" Amount "].sum().sort_values()

    # Save Summary to CSV.
    #summary.to_csv(summary_output, header = ["Total"])
    #print(f"Summary saved to {summary_output}.")


if __name__ == "__main__":
    categorize_bank_data()