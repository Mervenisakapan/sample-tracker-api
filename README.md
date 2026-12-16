# Sample Tracker API

A Python backend service for validating and managing laboratory sample records.

## Features

Pydantic v2 data validation (SampleRecord, SampleUpdate, LAB- code formatting, rejected status note rule)
In-memory CRUD service (SampleService) with custom exceptions and logging
16 unit tests with pytest and fixtures

## Tech Stack

Python 3.12, Pydantic v2, Pytest

## Run Tests

python -m venv .venv  
.venv\Scripts\Activate.ps1
pip install pydantic pytest
pytest
