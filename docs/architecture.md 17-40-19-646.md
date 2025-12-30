# Lead Qualification Bot – Architecture

## Overview

This bot reads leads from a CSV file, computes a simple score and segment for
each lead, and writes the results to a new CSV.

- Input: `examples/sample_input.csv`
- Output: `examples/sample_output.csv`

## Components

- `src/main.py`
  - Logging setup
  - Path resolution
  - `read_leads()` – load and validate rows
  - `score_lead()` – compute numeric score and segment
  - `qualify_leads()` – apply scoring to all leads
  - `write_output()` – write qualified leads to CSV

## Data Flow

```text
Leads CSV (examples/sample_input.csv)
      │
      ▼
read_leads()
      │
      ▼
qualify_leads()  (uses score_lead())
      │
      ▼
write_output()   → examples/sample_output.csv
```

## Error Handling

- Missing input file → error log and abort.
- Empty file → warning, then abort.
- Non-numeric fields for numeric columns (employees, visits, opens)
  → treated as zero.

## Future Improvements

- Externalize scoring configuration (e.g. JSON or YAML rules).
- Add support for exporting directly to a CRM or marketing tool.
- Provide more advanced segmentation (e.g. scoring per industry or region).
