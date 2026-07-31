"""
ingest.py - Simulates pulling raw viewing events from an upstream API/Kafka topic
and landing them in the raw zone (S3-style path), partitioned by date.

In a real system this would be a Kafka consumer or an API pull with pagination
(see 02-Python/01-core-for-de.md for the pagination pattern this mirrors).
"""
import argparse
import json
import logging
import random
import uuid
from datetime import datetime, timedelta
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")
logger = logging.getLogger("ingest")

GENRES = ["drama", "comedy", "thriller", "documentary", "sci-fi", "romance"]


def generate_viewing_events(run_date: str, n_events: int = 5000) -> list[dict]:
    """Simulate raw viewing events for a given date, including realistic messiness:
    duplicates, a few malformed rows, and one 'viral title' causing skew."""
    events = []
    viral_content_id = "content_0007"  # intentionally skewed content, mirrors real skew problems

    for _ in range(n_events):
        content_id = viral_content_id if random.random() < 0.35 else f"content_{random.randint(1, 200):04d}"
        event = {
            "event_id": str(uuid.uuid4()),
            "user_id": f"user_{random.randint(1, 1000):05d}",
            "content_id": content_id,
            "session_id": f"sess_{random.randint(1, 3000):06d}",
            "genre": random.choice(GENRES),
            "watch_seconds": random.randint(30, 5400),
            "content_length_seconds": random.choice([1800, 2700, 5400]),
            "event_time": (
                datetime.strptime(run_date, "%Y-%m-%d") + timedelta(seconds=random.randint(0, 86399))
            ).isoformat(),
            "device": random.choice(["tv", "mobile", "web", "tablet"]),
        }
        events.append(event)

    # Inject realistic messiness: ~1% duplicate events (client retry simulation)
    duplicates = random.sample(events, k=max(1, n_events // 100))
    events.extend(duplicates)

    return events


def write_raw_zone(events: list[dict], run_date: str, base_path: str = "data/raw/viewing_events"):
    out_dir = Path(base_path) / run_date
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "events.json"
    with open(out_file, "w") as f:
        for event in events:
            f.write(json.dumps(event) + "\n")
    logger.info("Wrote %s raw events to %s", len(events), out_file)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", required=True, help="Run date YYYY-MM-DD")
    parser.add_argument("--n-events", type=int, default=5000)
    args = parser.parse_args()

    events = generate_viewing_events(args.date, args.n_events)
    write_raw_zone(events, args.date)

# ---
# (c) Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703
# Radha Vallabh Shree Harivansh - "Change is the law of the universe." - Bhagavad Gita
