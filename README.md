# Automated Lead Qualification & Scoring Bot

## 🔍 Problem
Manually reviewing and qualifying leads is slow and inconsistent, especially when dealing with large volumes of input data.

## ✅ Solution
This Python automation bot evaluates and scores leads based on predefined criteria, helping teams prioritize high-quality prospects automatically.

## 🚀 Features
- Reads `examples/sample_input.csv` with fields like `email, company_size, website_visits, email_opens, demo_requested`.
- Applies a rule-based scoring model (company size, activity, demo request).
- Assigns a segment: **HOT**, **WARM**, or **COLD**.
- Writes enriched leads to `examples/sample_output.csv`.

## 🛠 Tech Stack
- Python
- Data processing
- Rule-based scoring
- Automation workflows

## How to run (DEMO)
```bash
cd lead-qualification-bot
python src/main.py
```
## 🎯 Use Cases
- Sales pipeline automation
- Lead prioritization
- CRM data preprocessing
  
If no input exists, the bot creates a small demo CSV automatically.

## Inputs & outputs
- **Input:** `examples/sample_input.csv` (raw leads).
- **Output:** `examples/sample_output.csv` with `score` and `segment` columns added.

## 📦 Ready-made Automation Pack
Looking for a plug-and-play lead qualification solution?
👉 https://khalidelfakir.gumroad.com
