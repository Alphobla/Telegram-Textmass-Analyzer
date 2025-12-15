import json
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path

try:
    import matplotlib.pyplot as plt
    from matplotlib.dates import MonthLocator, num2date
    from matplotlib.ticker import FuncFormatter
except ImportError as exc:
    raise SystemExit(
        "matplotlib wird für dieses Skript benötigt. Installiere es mit 'pip install matplotlib'."
    ) from exc

GERMAN_MONTHS = [
    "Januar",
    "Februar",
    "März",
    "April",
    "Mai",
    "Juni",
    "Juli",
    "August",
    "September",
    "Oktober",
    "November",
    "Dezember",
]


def _extract_text(message):
    """Return message text as a string regardless of Telegram export format."""
    text = message.get("text")
    if isinstance(text, str):
        return text
    if isinstance(text, list):
        parts = []
        for item in text:
            if isinstance(item, str):
                parts.append(item)
            elif isinstance(item, dict):
                parts.append(item.get("text", ""))
        return "".join(parts)
    return ""


def _month_start(dt):
    """Return the first day of the month for the given datetime."""
    return datetime(dt.year, dt.month, 1)


def _iterate_months(start, end):
    current = start
    while current <= end:
        yield current
        if current.month == 12:
            current = datetime(current.year + 1, 1, 1)
        else:
            current = datetime(current.year, current.month + 1, 1)


def load_monthly_word_counts(messages):
    """Aggregate total word counts for each month."""
    monthly_counts = defaultdict(int)

    for message in messages:
        if message.get("type") != "message":
            continue

        date_str = message.get("date")
        if not date_str:
            continue

        try:
            timestamp = datetime.fromisoformat(date_str)
        except ValueError:
            continue

        text = _extract_text(message).strip()
        if not text:
            continue

        words = len(text.split())
        if words == 0:
            continue

        monthly_key = _month_start(timestamp)
        monthly_counts[monthly_key] += words

    return monthly_counts


def _format_month(x, _pos):
    dt = num2date(x)
    name = GERMAN_MONTHS[dt.month - 1]
    return f"{name} {dt.strftime('%y')}"


def main():
    script_dir = Path(__file__).resolve().parent
    data_path = script_dir / "result.json"

    if not data_path.exists():
        raise SystemExit(f"Telegram-Export wurde nicht gefunden: {data_path}")

    with data_path.open(encoding="utf-8") as handle:
        export = json.load(handle)

    messages = export.get("messages", [])
    monthly_counts = load_monthly_word_counts(messages)

    if not monthly_counts:
        raise SystemExit("Keine Textnachrichten zum Plotten gefunden.")

    first_month = min(monthly_counts)
    last_month = max(monthly_counts)

    months = list(_iterate_months(first_month, last_month))
    totals = [monthly_counts.get(month, 0) for month in months]

    plt.figure(figsize=(11, 6))
    plt.plot(months, totals, marker="o")
    plt.xlabel("Monat")
    plt.ylabel("Wörter pro Monat")
    plt.title("Chatmasse Elz")
    plt.grid(True, linestyle="--", alpha=0.3)

    ax = plt.gca()
    ax.xaxis.set_major_locator(MonthLocator(interval=2))
    ax.xaxis.set_major_formatter(FuncFormatter(_format_month))
    plt.xticks(rotation=45, ha="right")

    ax.set_xlim(months[0], months[-1] + timedelta(days=31))

    thresholds = [
        (200, "ja ok ab und zu in kontakt", "tab:blue"),
        (500, "hm schon so friendship am start oder wie??", "tab:orange"),
        (1000, "jo ab hier wirds langsam sus", "tab:green"),
        (6000, "server überlastet pls holt euch telegram pro", "tab:red"),
    ]

    label_x = months[-1] + timedelta(days=10)
    for value, label, color in thresholds:
        ax.axhline(value, color=color, linestyle=":", linewidth=1.5)
        ax.text(
            label_x,
            value,
            label,
            color=color,
            va="bottom",
            ha="left",
            fontsize=9,
        )

    plt.tight_layout()

    output_path = script_dir / "monatliche_wortanzahl.png"
    plt.savefig(output_path, dpi=150)
    print(f"Plot der monatlichen Wortanzahl gespeichert unter: {output_path}")

    try:
        plt.show()
    except Exception:
        plt.close()


if __name__ == "__main__":
    main()
