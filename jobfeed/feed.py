
"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""

import json
import re
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode


CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai"
}


def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def normalize_city(city):
    city = city.strip().lower()
    return CITY_ALIASES.get(city, city.title())


def min_years(experience):
    experience = experience.lower()

    if "fresher" in experience or "intern" in experience:
        return 0

    numbers = re.findall(r"\d+", experience)
    return int(numbers[0]) if numbers else None


def is_fresher(job):
    years = min_years(job["experience"])
    return years is not None and years <= 1


def clean_url(url):
    parts = urlsplit(url)

    tracking_parameters = {
        "fbclid",
        "gclid",
        "mc_cid",
        "mc_eid"
    }

    query_parameters = parse_qsl(
        parts.query,
        keep_blank_values=True
    )

    clean_parameters = [
        (key, value)
        for key, value in query_parameters
        if not key.lower().startswith("utm_")
        and key.lower() not in tracking_parameters
    ]

    clean_query = urlencode(clean_parameters)

    return urlunsplit((
        parts.scheme,
        parts.netloc,
        parts.path,
        clean_query,
        parts.fragment
    ))


def clean_job_urls(job):
    cleaned_job = dict(job)

    for field, value in cleaned_job.items():
        field_name = field.lower()

        is_url_field = (
            field_name in ("url", "link")
            or field_name.endswith("_url")
            or field_name.endswith("_link")
        )

        if is_url_field and isinstance(value, str):
            cleaned_job[field] = clean_url(value)

    return cleaned_job


def dedupe(jobs):
    seen = set()
    unique_jobs = []

    for job in jobs:
        key = (
            str(job["company"]).strip().casefold(),
            str(job["title"]).strip().casefold(),
            normalize_city(str(job["city"])).casefold()
        )

        if key not in seen:
            seen.add(key)
            unique_jobs.append(clean_job_urls(job))

    return unique_jobs


def fresher_feed(jobs):
    return [
        dict(job, city=normalize_city(job["city"]))
        for job in dedupe(jobs)
        if is_fresher(job)
    ]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    results = dedupe(jobs)

    results = [
        dict(job, city=normalize_city(job["city"]))
        for job in results
    ]

    if city:
        target_city = normalize_city(city).casefold()
        results = [
            job for job in results
            if job["city"].casefold() == target_city
        ]

    if role_contains:
        keyword = role_contains.strip().casefold()
        results = [
            job for job in results
            if keyword in job["title"].casefold()
        ]

    if fresher_only:
        results = [
            job for job in results
            if is_fresher(job)
        ]

    results.sort(
        key=lambda job: job.get("posted_on") or "",
        reverse=True
    )

    return results

