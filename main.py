#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027 (round 2 entry).

Writes a single bold prediction line to /output/entry.txt.
"""
import os

ENTRY = "On 1 July 2027 OpenAI buys 50,000 BTC with compute revenue while Foundry USA redirects 12 percent of its hashrate to AI training, and GPU rental income tops block rewards for the first time."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
