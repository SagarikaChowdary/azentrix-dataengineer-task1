import pandas as pd

def transform_data(df):

    print("Transforming data...")

    # Keep only required columns
    df = df[["country", "date", "value"]]

    # Extract country name
    df["country"] = df["country"].apply(lambda x: x["value"])

    # Rename columns
    df.columns = ["country", "year", "population"]

    # Remove null population values
    df = df.dropna(subset=["population"])

    # Convert data types
    df["year"] = df["year"].astype(int)
    df["population"] = df["population"].astype(int)

    # Derived Column 1
    df["population_millions"] = round(df["population"] / 1000000, 2)

    # Derived Column 2
    
    df["growth_category"] = pd.cut(
    df["population_millions"],
    bins=[0, 500, 1000, 2000],
    labels=["Low", "Medium", "High"]
    )

    return df