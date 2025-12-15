# Telegram Text Mass Analyzer

A Python script that analyzes Telegram chat exports and visualizes monthly word count trends over time.

## Features

- Analyzes Telegram JSON export files
- Counts words per month across the entire chat history
- Generates a line chart showing chat activity over time
- Includes activity level thresholds with visual indicators
- Supports both simple and formatted text messages

## Requirements

- Python 3.6+
- matplotlib

## Installation

Install the required dependency:

```bash
pip install matplotlib
```

## Usage

1. Export your Telegram chat as JSON:
   - Open Telegram Desktop
   - Go to Settings > Advanced > Export Telegram data
   - Select "Machine-readable JSON" format
   - Choose the chat you want to analyze
   - Export and save the `result.json` file

2. Place the `result.json` file in the same directory as `analyzer.py`

3. Run the analyzer:

```bash
python analyzer.py
```

4. The script will generate a PNG file (`monatliche_wortanzahl.png`) showing the monthly word count chart

## Output

The generated chart includes:
- Monthly word counts plotted over time
- Activity level thresholds:
  - **Low activity** (200 words/month) - Blue
  - **Moderate activity** (500 words/month) - Orange
  - **High activity** (1,000 words/month) - Green
  - **Very high activity** (6,000 words/month) - Red

## How It Works

The script:
1. Loads the Telegram JSON export file
2. Extracts text content from messages (handles both string and formatted text)
3. Counts words for each message
4. Aggregates word counts by month
5. Creates a visualization with matplotlib
6. Saves the chart as a PNG image

## License

Free to use and modify.
