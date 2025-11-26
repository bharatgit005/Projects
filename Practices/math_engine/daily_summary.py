from datetime import datetime
import os

SUMMARY_FILE = "daily_progress.txt"

def write_summary(day_number: int, summary: str):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    entry = (
        f"=== Day {day_number} ===\n"
        f"Timestamp: {timestamp}\n"
        f"{summary.strip()}\n\n"
    )

    # Append mode — keeps history
    with open(SUMMARY_FILE, "a", encoding="utf-8") as f:
        f.write(entry)

    print(f"Summary for Day {day_number} recorded.")


if __name__ == "__main__":
    print("Enter day number:")
    day = int(input("> ").strip())

    print("\nEnter your summary (finish input with an empty line):")

    lines = []
    while True:
        line = input()
        if line.strip() == "":
            break
        lines.append(line)

    summary_text = "\n".join(lines)

    write_summary(day, summary_text)