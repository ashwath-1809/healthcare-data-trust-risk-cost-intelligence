import os
import sys
import csv
import subprocess
from datetime import datetime

# Project root directory
PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../")
)

# Pipeline execution log
REPORTS_DIR = os.path.join(PROJECT_ROOT, "reports")
os.makedirs(REPORTS_DIR, exist_ok=True)

LOG_FILE = os.path.join(
    REPORTS_DIR,
    "pipeline_execution_log.csv"
)

# Pipeline stages
PIPELINE_STAGES = [
    ("Data Generation", "src/ingestion/generate_data.py"),
    ("Data Profiling", "src/quality/profile_all_datasets.py"),
    ("Data Quality Checks", "src/quality/quality_checks.py"),
    ("Quality Report", "src/quality/quality_report.py"),
    ("Data Contract Validation", "src/quality/validate_contract.py"),
    ("Data Observability", "src/observability/monitoring.py"),
    ("Incident Summary", "src/observability/incident_summary.py"),
    ("Data Classification", "src/governance/data_classification.py"),
    ("Data Ownership", "src/governance/data_ownership.py"),
    ("Business Glossary", "src/governance/business_glossary.py"),
    ("Access Control", "src/governance/access_control.py"),
    ("MySQL Data Loading", "src/database/load_datasets.py"),
]


def execute_stage(stage_name, script_path):

    full_path = os.path.join(PROJECT_ROOT, script_path)

    print("\n" + "=" * 55)
    print(f"Executing: {stage_name}")
    print("=" * 55)

    if not os.path.exists(full_path):
        print(f"ERROR: Script not found: {script_path}")
        return "FAILED"

    # MySQL loader requires an interactive password prompt
    if script_path == "src/database/load_datasets.py":

        result = subprocess.run(
            [sys.executable, full_path],
            cwd=PROJECT_ROOT
        )

    else:

        result = subprocess.run(
            [sys.executable, full_path],
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True
        )

        if result.stdout:
            print(result.stdout)

        if result.stderr:
            print(result.stderr)

    if result.returncode == 0:
        print(f"{stage_name}: SUCCESS")
        return "SUCCESS"

    print(f"{stage_name}: FAILED")
    return "FAILED"


def main():

    execution_time = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    results = []

    for stage_name, script_path in PIPELINE_STAGES:

        status = execute_stage(stage_name, script_path)

        results.append({
            "Execution Time": execution_time,
            "Stage": stage_name,
            "Status": status
        })

        if status == "FAILED":
            print("\nPipeline stopped because a stage failed.")
            break

    # Save execution history
    file_exists = os.path.exists(LOG_FILE)

    with open(
        LOG_FILE,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "Execution Time",
                "Stage",
                "Status"
            ]
        )

        if not file_exists:
            writer.writeheader()

        writer.writerows(results)

    print("\n" + "=" * 55)
    print("PIPELINE EXECUTION SUMMARY")
    print("=" * 55)

    for result in results:
        print(
            f"{result['Stage']}: {result['Status']}"
        )

    print(f"\nExecution log saved at: {LOG_FILE}")


if __name__ == "__main__":
    main()