import time
from pathlib import Path

import pandas as pd

def extract(path):
    """Read a penguins CSV file into a DataFrame, treating 'NA' as missing."""
    penguins = pd.read_csv(path, na_values="NA")
    return penguins


def remove_duplicates(df):
    """Drop duplicate rows from DataFrame."""
    return df.drop_duplicates().reset_index(drop=True)


def reject_missing_mass(df):
    """Remove rows from DataFrame with missing mass and returns kept rows and count of rejected rows."""
    has_mass = df["body_mass_g"].notna()
    kept = df[has_mass]
    rejected = len(df) - len(kept)
    return kept, rejected


def add_mass_kg(df):
    """Add new column converting mass to kg."""
    df = df.copy()
    df["body_mass_kg"] = df["body_mass_g"] / 1000
    return df


def summarize(df):
    """Group by species and island; return penguin count and average mass (kg), rounded to 3 decimals."""
    summary = df.groupby(["species", "island"], as_index=False).agg(count=("body_mass_kg", "size"), avg_mass_kg=("body_mass_kg", "mean")).round(3)
    return summary


def transform(df):
    """Run the transform pipeline for the penguins DataFrame."""
    no_duplicates = remove_duplicates(df)
    kept, rejected = reject_missing_mass(no_duplicates)
    kilograms = add_mass_kg(kept)
    final = summarize(kilograms)
    return final, rejected


def load(df, path):
    """Load transformed data into new CSV file."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    return path


def run_pipeline(input_path, output_path):
    """Run finalized pipeline and return summary and the rejected count."""
    start = time.perf_counter()
    df = extract(input_path)
    summary, rejected = transform(df)
    load(summary, output_path)
    end = time.perf_counter()
    print(f"Read {len(df)} rows, rejected {rejected}, wrote {len(summary)} groups to {output_path}")
    print(f"Elapsed time: {end - start:.3f} seconds")
    return summary, rejected
