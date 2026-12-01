"""
Automated HTTP benchmarking using Oha.
Targets an independent local REST API.
"""

import argparse
import subprocess
import shutil


def run_benchmark(request_count, concurrency):
    """Execute an HTTP benchmark."""

    if shutil.which("oha") is None:
        raise RuntimeError(
            "Oha is not installed."
        )

    if not 1 <= concurrency <= request_count:
        raise ValueError(
            "Concurrency must be positive and "
            "cannot exceed the request count."
        )

    command = [
        "oha",
        "-n", str(request_count),
        "-c", str(concurrency),
        "http://127.0.0.1:8000/products"
    ]

    print("Starting HTTP benchmark...")
    print(f"Requests: {request_count}")
    print(f"Concurrency: {concurrency}")

    subprocess.run(command, check=True)


def main():
    parser = argparse.ArgumentParser(
        description="Local API benchmark"
    )

    parser.add_argument(
        "--requests",
        type=int,
        default=100
    )

    parser.add_argument(
        "--concurrency",
        type=int,
        default=5
    )

    args = parser.parse_args()

    try:
        run_benchmark(
            args.requests,
            args.concurrency
        )

    except (
        RuntimeError,
        ValueError,
        subprocess.CalledProcessError
    ) as error:
        parser.exit(1, f"Benchmark failed: {error}\n")


if __name__ == "__main__":
    main()
