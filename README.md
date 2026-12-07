# Beep Job Feed API

A Python-based job feed and backend search API that cleans and filters 325 fictional job postings to help freshers find relevant opportunities.

## Features

- Case-insensitive city normalization and aliases.
- Minimum experience-year parsing.
- Duplicate job removal using company, title, and city.
- Removal of URL tracking parameters.
- Fresher-only filtering by default.
- Search by city and role keyword.
- Results sorted by newest posting date.
- Flask REST API returning JSON.

## Installation

```bash
pip install -r requirements.txt
```

## Run Tests

```bash
python3 -m pytest -v
```

## Start the API

```bash
python3 app.py
```

The API runs at `http://127.0.0.1:5000`.

## API Endpoint

**GET `/jobs`**

Optional parameters:
- `city`: Filter jobs by city.
- `q`: Search within job titles.

Example:

`http://127.0.0.1:5000/jobs?city=Pune&q=analyst`

The API returns matching fresher jobs as JSON, sorted newest first.

## Dataset

The project uses 325 fictional job postings stored in `data/jobs.json`.