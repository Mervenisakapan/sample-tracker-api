# Sample Tracker API

A Python backend service for validating and managing laboratory sample records.

## Features

Pydantic v2 validation (LAB- sample code normalization, rejected status note rule)
PostgreSQL persistence with SQLAlchemy 2.0 ORM (samples & users tables)
JWT authentication with bcrypt password hashing & protected write endpoints
Docker & Docker Compose setup with persistent volume, 20 pytest tests, and GitHub Actions CI

## Tech Stack

Python 3.12 · FastAPI · Pydantic v2 · SQLAlchemy 2.0 · PostgreSQL · PyJWT & bcrypt · Pytest · Docker Compose · GitHub Actions

## Quick Start (Docker) (komut bloğu içinde):

docker compose up --build
Swagger UI: http://127.0.0.1:8000/docs

## Key Endpoints:

GET /health — Health check

POST /auth/register & POST /auth/login — User registration & JWT token

GET /samples, GET /samples/{code} — List & fetch samples

POST /samples, PATCH /samples/{code}, DELETE /samples/{code} — Protected CRUD (Bearer JWT required)
