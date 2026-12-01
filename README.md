# api-performance-testing
A REST API performance testing project using Grafana k6, Oha and Python, demonstrating load testing, latency analysis, automated reporting and CI/CD integration.

# API Performance Testing and Automation

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat&logo=javascript&logoColor=black)
![k6](https://img.shields.io/badge/Grafana_k6-7D64FF?style=flat&logo=k6&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat&logo=flask&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat&logo=githubactions&logoColor=white)

## Overview

This project explores practical approaches to REST API
performance testing, automated quality validation and
structured test reporting.

The main objective is to demonstrate how API performance
can be evaluated under different traffic conditions using
open-source testing tools.

A lightweight local REST API provides an independent
testing environment without requiring external services,
production data or authentication credentials.

## Key Features

- REST API functionality and response validation
- Smoke testing using Grafana k6
- Load testing with configurable virtual users
- Latency and error rate threshold validation
- HTTP benchmarking using Oha
- Python-based test execution
- JUnit XML report generation
- Automated testing through GitHub Actions

## Technologies

| Technology | Purpose |
|---|---|
| Python | Test automation and reporting |
| JavaScript | Performance test scripting |
| Grafana k6 | Smoke and load testing |
| Oha | HTTP performance benchmarking |
| Flask | Local demonstration REST API |
| Pytest | Functional testing |
| JUnit XML | Structured test reporting |
| GitHub Actions | Continuous integration |

## Workflow Overview

![Testing Workflow](assets/workflow.png)

## Performance Metrics

The project explores the following metrics:

| Metric | Description |
|---|---|
| Median latency | Typical response time |
| P95 latency | Response time within which 95% of requests complete |
| P98 latency | Response time within which 98% of requests complete |
| Throughput | Requests processed per second |
| Error rate | Percentage of unsuccessful requests |
| HTTP status codes | Response status distribution |

## Sample Visualizations

### Response Time Analysis

![Response Latency](assets/latency.png)

### HTTP Response Distribution

![Response Status](assets/response-status.png)

The visualizations contain illustrative metrics and do not
represent actual production benchmark results.

## Code Examples

| File | Description |
|---|---|
| mock_api.py | Independent local REST API |
| smoke_test.js | Basic API functionality validation |
| load_test.js | Performance testing under increasing load |
| run_benchmark.py | Python-based Oha test execution |
| generate_report.py | Structured JUnit XML reporting |
| test_api.py | Automated functional tests |
| ci.yml | Continuous integration workflow |

## Installation

Clone this repository and install the Python dependencies:

```bash
git clone https://github.com/AnjumeeJeba/api-performance-testing.git
cd api-performance-testing
pip install -r requirements.txt
```

Grafana k6 and Oha must be installed separately.

## Usage

Start the local demonstration API:

```bash
python demo/mock_api.py
```

In a separate terminal, execute the performance tests:

```bash
k6 run examples/smoke_test.js
k6 run examples/load_test.js
python examples/run_benchmark.py
```

Generate an illustrative JUnit report:

```bash
python examples/generate_report.py
```

Run the automated functional tests:

```bash
python -m pytest -v
```

## Professional Experience

Through my professional experience, I have worked with:

- REST API testing and validation
- Automated performance testing using Grafana k6 and Oha
- Scenario-based testing and workload configuration
- Latency analysis and performance thresholds
- AWS CloudWatch monitoring
- GitLab CI/CD integration
- Automated test reporting and quality validation

This repository demonstrates selected general engineering
concepts through independent implementations.

## Disclaimer

This is an independent personal portfolio project designed
to demonstrate general software testing and automation
skills.

All examples use fictional data and a local demonstration
environment.

No proprietary company source code, internal API endpoints,
production datasets, confidential configurations or actual
company performance metrics are included.

This project is not affiliated with or endorsed by
any employer.
