"""Task 2: CSV/JSON files, HTTP requests and environment variables."""
import csv
import json
import os
from pathlib import Path

import requests
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
load_dotenv(ROOT / ".env")
API_KEY = os.getenv("API_KEY")  # Example placeholder; not needed by JSONPlaceholder.


def convert_csv_files():
    with (DATA / "employees.csv").open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    for row in rows:
        row["id"] = int(row["id"])
        row["salary"] = int(row["salary"])

    with (DATA / "employees.json").open("w", encoding="utf-8") as f:
        json.dump(rows, f, indent=4)

    high_earners = [row for row in rows if row["salary"] > 50000]
    with (DATA / "high_earners.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(high_earners)

    print(f"Rows read: {len(rows)} | High earners: {len(high_earners)}")


def fetch_users():
    url = "https://jsonplaceholder.typicode.com/users"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        users = response.json()
        for user in users[:3]:
            print(f'{user.get("id")} - {user.get("name")} - {user.get("email")}')

        # Safely read nested JSON fields with .get().
        parsed = [
            {
                "id": user.get("id"),
                "name": user.get("name"),
                "email": user.get("email"),
                "city": user.get("address", {}).get("city"),
                "company": user.get("company", {}).get("name"),
            }
            for user in users
        ]
        with (DATA / "users.json").open("w", encoding="utf-8") as f:
            json.dump(parsed, f, indent=4)

    except requests.exceptions.Timeout:
        print("Request timed out")
    except requests.exceptions.ConnectionError:
        print("Connection error: check your internet connection")
    except requests.exceptions.HTTPError as error:
        print("HTTP error:", error)

    # Deliberately request a missing resource to demonstrate HTTP 404.
    try:
        missing = requests.get(
            "https://jsonplaceholder.typicode.com/users/9999", timeout=5
        )
        if missing.status_code == 404:
            print("/users/9999 -> 404 Not found")
        else:
            missing.raise_for_status()
    except requests.exceptions.Timeout:
        print("404 test timed out")
    except requests.exceptions.ConnectionError:
        print("404 test connection error")


if __name__ == "__main__":
    convert_csv_files()
    fetch_users()
