#!/usr/bin/env python3
"""
Smile Dublin — Patient Retention AI System
Main entry point. Runs the Coordinator Agent which orchestrates all 7 agents.

Usage:
    python main.py                  # Run full coordinator
    python main.py --agent feedback # Run a single agent
    python main.py --list           # List available agents
"""

import argparse
import sys
import json
from pathlib import Path


def run_coordinator():
    from agents.coordinator_agent import CoordinatorAgent
    agent = CoordinatorAgent()
    return agent.run()


def run_single_agent(name: str):
    agents_map = {
        "feedback":  ("agents.feedback_agent",        "FeedbackAgent"),
        "access":    ("agents.access_agent",           "AccessAgent"),
        "comms":     ("agents.communication_agent",    "CommunicationAgent"),
        "reactivation": ("agents.reactivation_agent", "ReactivationAgent"),
        "digital":   ("agents.digital_presence_agent","DigitalPresenceAgent"),
        "reputation":("agents.reputation_agent",       "ReputationAgent"),
        "coordinator":("agents.coordinator_agent",     "CoordinatorAgent"),
    }

    if name not in agents_map:
        print(f"Unknown agent '{name}'. Use --list to see options.")
        sys.exit(1)

    module_path, class_name = agents_map[name]
    import importlib
    module = importlib.import_module(module_path)
    agent_class = getattr(module, class_name)
    agent = agent_class()
    return agent.run()


def main():
    parser = argparse.ArgumentParser(
        description="Smile Dublin Patient Retention AI System"
    )
    parser.add_argument(
        "--agent", "-a",
        type=str,
        help="Run a specific agent (feedback, access, comms, reactivation, digital, reputation, coordinator)",
    )
    parser.add_argument(
        "--list", "-l",
        action="store_true",
        help="List all available agents",
    )
    parser.add_argument(
        "--json", "-j",
        action="store_true",
        help="Output result as JSON",
    )
    args = parser.parse_args()

    if args.list:
        print("\nAvailable agents:")
        print("  feedback     — Feedback Intelligence Agent")
        print("  access       — Access Optimisation Agent")
        print("  comms        — Patient Communication Agent")
        print("  reactivation — Reactivation Agent")
        print("  digital      — Digital Presence Agent")
        print("  reputation   — Reputation Management Agent")
        print("  coordinator  — Coordinator Agent (runs all)")
        print("\nRun all: python main.py")
        print("Run one: python main.py --agent feedback\n")
        return

    if args.agent:
        result = run_single_agent(args.agent)
    else:
        result = run_coordinator()

    if args.json:
        print(json.dumps(result, indent=2, default=str))


if __name__ == "__main__":
    main()
