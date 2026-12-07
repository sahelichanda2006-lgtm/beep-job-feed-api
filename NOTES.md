
# Implementation Notes

- Fixed case-insensitive city normalization and city aliases.
- Fixed minimum experience-year parsing.
- Added duplicate removal using company, title, and normalized city.
- Removed tracking parameters from job URLs.
- Added job search by city and role keyword.
- Added fresher-only filtering by default.
- Sorted search results by posting date, newest first.
- Added Flask GET /jobs endpoint returning JSON.
- Tests: all 3 original tests passed using pytest.
- Incomplete items: none known.