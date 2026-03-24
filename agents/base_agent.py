"""
Base Agent class for the Smile Dublin Patient Retention AI System.
All agents inherit from this base.
"""

import csv
import json
import os
from datetime import datetime
from pathlib import Path


DATA_DIR = Path(__file__).parent.parent / "data"
REPORTS_DIR = Path(__file__).parent.parent / "reports"
REPORTS_DIR.mkdir(exist_ok=True)


class BaseAgent:
    """Base class providing shared utilities for all agents."""

    def __init__(self, name: str):
        self.name = name
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.log_lines: list[str] = []

    def log(self, message: str):
        entry = f"[{self.name}] {message}"
        self.log_lines.append(entry)
        print(entry)

    def load_csv(self, filename: str) -> list[dict]:
        path = DATA_DIR / filename
        if not path.exists():
            self.log(f"WARNING: {filename} not found.")
            return []
        with open(path, newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))

    def save_report(self, filename: str, content: dict):
        path = REPORTS_DIR / filename
        with open(path, "w", encoding="utf-8") as f:
            json.dump(content, f, indent=2, default=str)
        self.log(f"Report saved → reports/{filename}")
        return path

    def run(self) -> dict:
        raise NotImplementedError("Each agent must implement run()")
