# Memory Freshness

Category: Project memory
Verified commit: 79380c6f94e756c33ffd8cb407e1678d95013392
Entry point: scripts/check-memory-freshness.py

Find out how OmniAgent flags outdated project notes before another agent relies on them.

## How it works

The checker reads the dates and confidence tags in `.ai/memory.md`, classifies each section, and reports what needs review. By default, a note becomes stale when it’s more than 30 days old.

### Read the memory

Load the Markdown file and split it into sections at horizontal separators. HTML comments are ignored before metadata is extracted.

- [Read and split the file](scripts/check-memory-freshness.py#L104-L120)
- [Example memory section](.ai/memory.md#L9-L15)

### Extract metadata

Read the heading, Last Updated date, Confidence tag, and any Stale Since date. The checker uses this metadata, not the meaning of the note.

- [Extract section metadata](scripts/check-memory-freshness.py#L136-L168)
- [Metadata patterns](scripts/check-memory-freshness.py#L67-L82)

### Classify entries

Check for a stale tag, a missing date, or UNKNOWN confidence before comparing dates. A valid date exactly 30 days old is still fresh at the default threshold; day 31 is stale.

- [Compare dates and assign a status](scripts/check-memory-freshness.py#L231-L265)
- [Apply tag and date rules](scripts/check-memory-freshness.py#L189-L229)

### Report results

The checker prints a summary or returns JSON. In CI mode, newly stale, missing-date, and UNKNOWN entries trigger a failing exit code. Entries already tagged stale are reported separately and don’t fail CI on their own.

- [Count results and emit JSON](scripts/check-memory-freshness.py#L506-L540)
- [Pre-commit hook](scripts/pre-commit#L20-L45)
- [GitHub Actions workflow](.github/workflows/memory-freshness.yml#L35-L57)

## What it cannot verify

Freshness is about metadata, not accuracy. A recently updated note can still be wrong; check the code and tests before treating it as fact.

## Why it exists

The workspace decision separates agent behavior from reusable project knowledge. The decision documents why the memory is shared; it doesn’t establish why 30 days was chosen.

- [Two-layer workspace decision](.ai/decisions.md#L25-L33)
