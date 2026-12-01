"""
Convert performance threshold results
into a standard JUnit XML report.

Supports illustrative results or a k6 JSON summary.
"""

import argparse
import json
import xml.etree.ElementTree as ET


def read_thresholds(file_path):
    """Extract threshold outcomes from a k6 summary."""

    with open(file_path, encoding="utf-8") as file:
        summary = json.load(file)

    results = {}

    for name, metric in summary.get("metrics", {}).items():
        for threshold, outcome in metric.get(
            "thresholds", {}
        ).items():

            if isinstance(outcome, dict):
                passed = outcome.get("ok")
            else:
                passed = outcome

            if not isinstance(passed, bool):
                raise ValueError(
                    "Unsupported threshold result format."
                )

            results[f"{name}: {threshold}"] = passed

    if not results:
        raise ValueError(
            "No threshold results found."
        )

    return results


def generate_report(results, output_file):
    """Generate a JUnit-compatible XML report."""

    failures = sum(
        not passed for passed in results.values()
    )

    suite = ET.Element(
        "testsuite",
        name="Performance Validation",
        tests=str(len(results)),
        failures=str(failures),
        errors="0"
    )

    for name, passed in results.items():
        case = ET.SubElement(
            suite,
            "testcase",
            name=name,
            classname="PerformanceTests"
        )

        if not passed:
            ET.SubElement(
                case,
                "failure",
                message="Threshold validation failed"
            )

    tree = ET.ElementTree(suite)
    ET.indent(tree, space="  ")

    tree.write(
        output_file,
        encoding="utf-8",
        xml_declaration=True
    )

    print(f"Total checks: {len(results)}")
    print(f"Passed: {len(results) - failures}")
    print(f"Failed: {failures}")
    print(f"Report saved: {output_file}")


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--input",
        help="Path to k6 summary JSON"
    )

    args = parser.parse_args()

    if args.input:
        results = read_thresholds(args.input)
    else:
        print("Using illustrative demo results.")

        results = {
            "Response latency": True,
            "Request error rate": True,
            "Throughput target": False
        }

    generate_report(
        results,
        "test_report.xml"
    )


if __name__ == "__main__":
    main()
