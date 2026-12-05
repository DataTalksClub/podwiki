# Sources

Raw podcast sources live in the neighboring DataTalksClub/content checkout:

```text
../content/podcasts/sNN/eMM.yaml             # episode record
../content/podcasts/sNN/eMM-transcript.yaml  # transcript
```

Each episode record is YAML containing:

- slug (the Podwiki key and citation slug), title, short, season, episode
- guest IDs, links (YouTube, Spotify, Apple), and image
- description, intro, summary, notes, and existing broad topics
- quotable clips with start and end offsets
- `transcript:` naming the sibling transcript file, whose `segments:` hold
  section headers and lines with speaker and timestamp

Guest profiles are still read from `../datatalksclub.github.io/_people`, books
from `../datatalksclub.github.io/_books`. Set `PODWIKI_PODCAST_SOURCE` to read
podcasts from another checkout.

This directory intentionally does not copy those files. The source scripts read
them in place and generate local podcast summaries, people records, book
records, JSON source indexes, and the compact archive summary used by agents.
Run `make sources` to sync `_podcast_summaries/`, `_people/`, `_books/`,
`artifacts/podcast/source-index.json`, and `sources/podcast-archive-summary.md`.
