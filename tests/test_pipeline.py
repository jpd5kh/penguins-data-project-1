from pathlib import Path

import pandas as pd

from penguins_data_project_1.pipeline import extract, remove_duplicates, reject_missing_mass, add_mass_kg, transform, load, run_pipeline
FIXTURE = Path(__file__).parent / "fixtures" / "penguins_small.csv"

def test_extract():
    """Confirm the extracted DataFrame from the dataset has the correct characteristics."""
    df = extract(FIXTURE)
    assert len(df) == 11
    assert list(df.columns) == ["species", "island", "bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g", "sex", "year"]
    assert pd.isna(df.loc[3, "body_mass_g"])


def test_remove_duplicates_drops_repeated_row():
    """Remove the one duplicated row within the tested DataFrame."""
    df = extract(FIXTURE)
    deduped = remove_duplicates(df)
    assert len(deduped) == 10


def test_reject_missing_mass_rejects_na_row():
    """Reject the all-NA row and keep the row only missing sex."""
    deduped = remove_duplicates(extract(FIXTURE))
    kept, rejected = reject_missing_mass(deduped)
    assert len(kept) == 9
    assert rejected == 1
    assert kept["sex"].isna().sum() == 1


def test_add_mass_kg_converts_grams():
    """The first penguin, 3750 g, becomes 3.75 kg."""
    df = add_mass_kg(extract(FIXTURE))
    assert df.loc[0, "body_mass_kg"] == 3.75


def test_transform_summary_values():
    """Check the correct kg calculation for Adelie and Torgerson penguins and the number rejected."""
    summary, rejected = transform(extract(FIXTURE))
    row = summary[(summary["species"] == "Adelie") & (summary["island"] == "Torgersen")]
    assert rejected == 1
    assert row["count"].iloc[0] == 3
    assert row["avg_mass_kg"].iloc[0] == 3.675


def test_load_writes_expected_columns_and_values(tmp_path):
    """Write a new CSV file with expected columns and values from summary."""
    summary, rejected = transform(extract(FIXTURE))
    out_file = load(summary, tmp_path / "summary.csv")
    saved = pd.read_csv(out_file)
    assert list(saved.columns) == ["species", "island", "count", "avg_mass_kg"]
    assert len(saved) == 5
    row_2 = saved[(saved["species"] == "Gentoo") & (saved["island"] == "Biscoe")]
    assert row_2["avg_mass_kg"].iloc[0] == 5.1


def test_complete_pipeline_matches_expected_summary(tmp_path):
    """Produce summary after running whole pipeline."""
    EXPECTED = Path(__file__).parent / "fixtures" / "expected_summary_small.csv"
    out_file = tmp_path / "summary.csv"
    summary, rejected = run_pipeline(FIXTURE, out_file)
    saved = pd.read_csv(out_file)
    expected = pd.read_csv(EXPECTED)
    pd.testing.assert_frame_equal(saved, expected)
    assert rejected == 1 
