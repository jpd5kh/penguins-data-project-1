import sys

from penguins_data_project_1.pipeline import run_pipeline

DEFAULT_INPUT = "data/penguins.csv"
DEFAULT_OUTPUT = "output/summary.csv"

def main() -> None:
    """Run the penguins ETL pipeline: main [input_csv] [output.csv]."""
    input_path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_INPUT
    output_path = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_OUTPUT
    run_pipeline(input_path, output_path)
