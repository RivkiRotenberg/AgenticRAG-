# Project Specification

## Overview
This project is a task management web app built with React and FastAPI.

## Database
We chose PostgreSQL for relational data storage.
All migrations handled via Alembic.

## UI Rules
- All Hebrew text must use RTL layout
- Except for API paths and code snippets

## Authentication
Using JWT tokens. Do not modify the auth hook without testing.
Expiry set to 24 hours.