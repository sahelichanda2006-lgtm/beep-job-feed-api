
# Implementation Notes
- Fixed case-insensitive city aliases and normalization.
- Fixed minimum experience parsing using the lowest year value.
- Removed duplicates using case-insensitive company, title and city.
- Cleaned tracking parameters from job URLs.
- Added city and role search with fresher-only filtering by default.
- Sorted results by posting date, newest first.
- Added Flask GET /jobs endpoint returning JSON.
- Tests: all 3 original tests passed.
- Discarded: no implementation discarded; frontend track not selected.
