"""Run the full pipeline on all test cases and compare against expected scripts.

Usage:
    cd backend
    python -m evaluation.run_pipeline
    python -m evaluation.run_pipeline ../data/cases/01_dc_power_supply
"""

import asyncio
import sys
from pathlib import Path

from app.config import settings  # noqa: F401 — triggers .env load
from app.db.sqlite import async_session, init_db
from app.db.neo4j import neo4j_driver
from app.services.pipeline_service import run_pipeline
from evaluation.compare_scripts import compare_scripts


async def run_case(case_dir: Path) -> dict:
    """Run pipeline on a single test case and return metrics."""
    test_desc = (case_dir / "test_description.md").read_text(encoding="utf-8")
    datasheet = (case_dir / "datasheet.md").read_text(encoding="utf-8")
    expected_yaml = (case_dir / "expected_test_script.yaml").read_text(encoding="utf-8")

    async with async_session() as session:
        generated_yaml = await run_pipeline(
            session=session,
            project_name=case_dir.name,
            test_description=test_desc,
            datasheet=datasheet,
        )

    metrics = compare_scripts(generated_yaml, expected_yaml)
    metrics["case"] = case_dir.name

    # Save generated output for inspection
    out_dir = case_dir / "generated"
    out_dir.mkdir(exist_ok=True)
    (out_dir / "test_script.yaml").write_text(generated_yaml, encoding="utf-8")

    return metrics


async def main():
    # Determine cases
    if len(sys.argv) > 1:
        case_dirs = [Path(sys.argv[1])]
    else:
        data_dir = Path(__file__).parent.parent.parent / "data" / "cases"
        case_dirs = sorted([d for d in data_dir.iterdir() if d.is_dir()])

    # Initialize backends
    await init_db()
    await neo4j_driver.connect()

    all_metrics = []
    for case_dir in case_dirs:
        print(f"\nProcessing: {case_dir.name}")
        try:
            metrics = await run_case(case_dir)
            all_metrics.append(metrics)

            print(f"  Device match: {metrics['device_name_match']}")
            print(f"  Category match: {metrics['device_category_match']}")
            print(f"  Test count: {metrics['generated_test_count']}/{metrics['expected_test_count']}")
            print(f"  Instrument recall: {metrics['instrument_recall']:.0%}")
            print(f"  Assertion accuracy: {metrics['assertion_accuracy']:.0%} ({metrics['assertion_matches']}/{metrics['assertion_total']})")
            print(f"  Parameter fill rate: {metrics['parameter_fill_rate']:.0%} ({metrics['parameters_filled']}/{metrics['parameters_total']})")
            print(f"  Structural: measure={metrics['all_tests_have_measure']}, assertions={metrics['all_tests_have_assertions']}")
        except Exception as e:
            print(f"  ERROR: {e}")
            all_metrics.append({"case": case_dir.name, "error": str(e)})

    # Summary
    valid = [m for m in all_metrics if "error" not in m]
    print(f"\n{'='*60}")
    print(f"Results: {len(all_metrics)} cases, {len(valid)} succeeded, {len(all_metrics) - len(valid)} errors")

    if valid:
        avg_assertion = sum(m["assertion_accuracy"] for m in valid) / len(valid)
        avg_recall = sum(m["instrument_recall"] for m in valid) / len(valid)
        test_count_matches = sum(1 for m in valid if m["test_count_match"])
        device_matches = sum(1 for m in valid if m["device_name_match"])

        print(f"Device name match: {device_matches}/{len(valid)}")
        print(f"Test count match: {test_count_matches}/{len(valid)}")
        print(f"Avg instrument recall: {avg_recall:.0%}")
        print(f"Avg assertion accuracy: {avg_assertion:.0%}")

    await neo4j_driver.close()


if __name__ == "__main__":
    asyncio.run(main())
