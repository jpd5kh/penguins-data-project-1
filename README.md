# Palmer Penguins ETL Pipeline

## Purpose
The purpose of this pipeline is to clean the penguins dataset and create an output of penguins grouped by species and island with their counts and average body mass in kilograms. The pipeline produces a CSV file with the complete summary of the penguins.

## Data source
Palmer Penguins dataset: data collected by Dr. Kristen Gorman and the Palmer Station Long Term Ecological Research Program, Antarctica. License: CC0. 

## Architecture
![Architecture diagram](assets/architecture_diagram.jpeg)

## Transformations
1. Drop duplicate rows
2. Delete rows with missing body mass (keep those only missing sex because sex isn't included in the summary)
3. Create new column converting body mass from g to kg
4. Group penguins by species, island with count and average body mass.

## Requirements
Only Docker is required. Python and all dependencies are installed inside the image.

## Build
```bash
docker build -t penguins-etl .
```

## Run
Run all commands from the project root after cloning
```bash
docker run --rm -v "$(pwd)/data:/app/data" -v "$(pwd)/output:/app/output" penguins-etl 
```
Expected printout (the elapsed time will vary slightly between runs):
```
Read 344 rows, rejected 2, wrote 5 groups to output/summary.csv
Elapsed time: 0.004 seconds
```

### Run Metrics
Each run prints:
- **Rows read:** records extracted from the input CSV
- **Rows rejected:** rows dropped because body mass is missing
- **Groups written:** species/island rows saved to the output file
- **Elapsed time:** total time for extract, transform and load

## Test
```bash
docker run --rm penguins-etl pytest -v
```
7 tests within tests/test_pipeline.py
- Extraction: test_extract
- Transformation: test_remove_duplicates_drops_repeated_row, test_add_mass_kg_converts_grams, test_transform_summary_values
- Invalid/missing data: test_reject_missing_mass_rejects_na_row
- Loading: test_load_writes_expected_columns_and_values
- Complete pipeline: test_complete_pipeline_matches_expected_summary

## Configuration
No environment variables are required. The pipeline reads data/penguins.csv and writes output/summary.csv. To use other paths, add them after the image name: 
```bash
docker run --rm -v "$(pwd)/data:/app/data" -v "$(pwd)/output:/app/output" penguins-etl penguins-data-project-1 data/penguins.csv output/custom_summary.csv
```

## Output
Written to output/summary.csv on the host (mounted volume, persists after container exits)

Example result: expected_output/summary.csv (shown below)

| species | island | count | avg_mass_kg |
|---|---|---|---|
| Adelie | Biscoe | 44 | 3.71
| Adelie | Dream | 56 | 3.688
| Adelie | Torgersen | 51 | 3.706
| Chinstrap | Dream | 68 | 3.733
| Gentoo | Biscoe | 123 | 5.076

## Credits
Horst AM, Hill AP, Gorman KB (2020). palmerpenguins: Palmer
   Archipelago (Antarctica) penguin data. R package version 0.1.0.
   https://allisonhorst.github.io/palmerpenguins/. doi:
   10.5281/zenodo.3960218.

Built with Python, pandas, pytest, uv, and Docker. Code licensed under MIT; see LICENSE.
