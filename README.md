# Lead Qualification Bot

Scores and segments leads based on engagement and profile data, producing a simple HOT / WARM / COLD qualification.

## What it does
- Reads `examples/sample_input.csv` with fields like `email, company_size, website_visits, email_opens, demo_requested`.
- Applies a rule-based scoring model (company size, activity, demo request).
- Assigns a segment: **HOT**, **WARM**, or **COLD**.
- Writes enriched leads to `examples/sample_output.csv`.

## How to run (DEMO)
```bash
cd lead-qualification-bot
python src/main.py
```

If no input exists, the bot creates a small demo CSV automatically.

## Inputs & outputs
- **Input:** `examples/sample_input.csv` (raw leads).
- **Output:** `examples/sample_output.csv` with `score` and `segment` columns added.
