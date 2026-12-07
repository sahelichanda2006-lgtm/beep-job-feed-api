# Beep Job Feed API

A Python-based job feed and backend search API that cleans and filters 325 fictional job postings to help freshers find relevant opportunities.

## Features

- Case-insensitive city normalization with city aliases.
- Minimum experience-year parsing.
- Duplicate job removal using company, title, and city.
- Removal of URL tracking parameters.
- Fresher-only job filtering by default.
- Search jobs by city and role keyword.
- Results sorted by newest posting date first.
- Flask REST API returning JSON.

## Project Structure

```text
job-feed-starter/
├── app.py
├── jobfeed/
│   ├── __init__.py
│   └── feed.py
├── data/
│   └── jobs.json
├── tests/
│   └── test_feed.py
├── NOTES.md
└── README.md
```

## Installation

Install the dependencies:

```bash
pip install flask pytest
```

## Run Tests

```bash
python3 -m pytest -v
```

## Start the API

Run from the project root:

```bash
python3 app.py
```

The API runs locally at `http://127.0.0.1:5000`.

## API Endpoint

**GET `/jobs`**

Optional query parameters:

- `city`: Filter jobs by city.
- `q`: Search for a keyword in the job title.

Example:

```text
http://127.0.0.1:5000/jobs?city=Pune&q=analyst
```

The API returns matching fresher jobs as JSON, sorted by posting date in descending order.

## Dataset

The project uses 325 fictional job postings stored in `data/jobs.json`.