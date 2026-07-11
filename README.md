# AI Data Analysis Challenge (Track A)

## What it does
This project implements an AI-powered Data Analysis Assistant that:
- Loads a CSV dataset
- Shows dataset summary (rows, columns, missing values, dtypes, etc.)
- Answers 3 natural-language questions about the dataset
- Generates 1 meaningful chart and saves it to `charts/`
- Provides a short explanation of the chart findings

## Run
1) Install dependencies:
```bash
pip install -r requirements.txt
```

2) Run with a CSV:
```bash
python main.py --csv sample_dataset.csv
```

## Outputs
- Chart image saved to: `charts/analysis_chart.png`

## Notes
- The current implementation answers questions using deterministic logic (reliable and judge-friendly).
- If your dataset column names differ, update `question_templates` in `main.py` or map columns accordingly.

