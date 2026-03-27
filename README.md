# Data-Driven API & Database Automation Framework

## Overview
This is a robust, Python-based automation framework designed to validate backend data integrity. Rather than relying solely on UI testing or superficial API status codes, this framework bypasses the frontend to interact directly with the application's APIs, and subsequently queries the MySQL database to ensure data is physically persisting as expected.

## The Problem It Solves
* **Flakiness:** Eliminates the instability associated with DOM-based UI automation.
* **Speed:** Executes end-to-end backend data validation in milliseconds.
* **False Positives:** Proves that an API `201 Created` response actually resulted in a database insertion, preventing silent data failures.

## Tech Stack
* **Language:** Python 3
* **Test Runner:** Pytest
* **HTTP Library:** Requests
* **Database Engine:** MySQL (mysql-connector-python)

## Architecture
* **API Object Model:** API endpoints are abstracted into reusable client classes (`api_clients/`) for clean test maintenance.
* **Database Helper:** A dedicated utility (`utils/db_helper.py`) securely manages local database connections and query execution.
* **Dynamic Data:** Tests utilize runtime data generation (e.g., timestamped emails) to prevent database key collisions across multiple CI/CD test runs.

## Local Setup Instructions
1. Clone the repository.
2. Create a virtual environment: `python3 -m venv venv`
3. Activate the environment: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Update the MySQL credentials in `utils/db_helper.py` to match your local database instance.
6. Run the test suite: `pytest -s -v tests/`