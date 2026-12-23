#!/usr/bin/env python3
"""Offline multiple-choice quiz; validates a separately supplied question bank."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import random
import sys

DEFAULT_BANK = Path(__file__).resolve().parent.parent / "question-bank.json"


def validate_bank(data):
    """Accept a nonempty question list or {questions: [...]}; reject ambiguity."""
    questions = data.get("questions") if isinstance(data, dict) else data
    if not isinstance(questions, list) or not questions:
        raise ValueError("Bank must be a nonempty list or an object containing a nonempty questions list")
    # Normalize supported numeric identifiers on copies, preserving the source bank.
    questions = [dict(question) if isinstance(question, dict) else question for question in questions]
    seen = set()
    for position, question in enumerate(questions, 1):
        if not isinstance(question, dict):
            raise ValueError(f"Question {position} must be an object")
        for field in ("id", "domain", "question", "answer", "explanation"):
            value = question.get(field)
            if field in ("id", "domain") and type(value) is int and value > 0:
                value = question[field] = str(value)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"Question {position}: {field} must be a nonempty string or supported positive integer identifier")
        if question["id"] in seen:
            raise ValueError(f"Question {position}: duplicate id")
        seen.add(question["id"])
        options = question.get("options")
        if not isinstance(options, dict) or not 2 <= len(options) <= 26:
            raise ValueError(f"Question {position}: options must map 2–26 letters to text")
        for label, text in options.items():
            if (not isinstance(label, str) or len(label) != 1 or label not in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
                    or not isinstance(text, str) or not text.strip()):
                raise ValueError(f"Question {position}: options require uppercase A–Z labels and nonempty text")
        if question["answer"] not in options:
            raise ValueError(f"Question {position}: answer must be an options label")
    return questions


def select_questions(questions, domain=None, limit=None, seed=0):
    if limit is not None and limit < 1:
        raise ValueError("limit must be positive")
    chosen = [question for question in questions if domain is None or question["domain"] == domain]
    random.Random(seed).shuffle(chosen)
    return chosen if limit is None else chosen[:limit]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bank", type=Path, default=DEFAULT_BANK)
    parser.add_argument("--domain", help="Exact domain string from the bank")
    parser.add_argument("--limit", type=int)
    parser.add_argument("--seed", type=int, default=0, help="Reproducible question order; default 0")
    parser.add_argument("--check", action="store_true", help="Validate entire bank without prompting")
    args = parser.parse_args(argv)
    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be positive")
    try:
        questions = validate_bank(json.loads(args.bank.read_text(encoding="utf-8")))
    except FileNotFoundError:
        print(f"Bank not found: {args.bank}. Supply --bank PATH or add ../question-bank.json. "
              "No questions are bundled by this script.", file=sys.stderr)
        return 2
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"Invalid or unreadable bank: {exc}", file=sys.stderr)
        return 2
    if args.check:
        counts = defaultdict(int)
        for question in questions:
            counts[question["domain"]] += 1
        print(f"Valid bank: {len(questions)} questions. Structural checks only; not content verification.")
        for domain, count in sorted(counts.items()):
            print(f"  {domain}: {count}")
        return 0
    chosen = select_questions(questions, args.domain, args.limit, args.seed)
    if not chosen:
        print("No questions match the domain filter.", file=sys.stderr)
        return 2
    scores = defaultdict(lambda: [0, 0])
    try:
        for number, question in enumerate(chosen, 1):
            print(f"\n{number}/{len(chosen)} [{question['domain']}] {question['question']}")
            for label, text in sorted(question["options"].items()):
                print(f"  {label}. {text}")
            while True:
                answer = input("Answer (letter, or q to quit): ").strip().upper()
                if answer == "Q" and "Q" not in question["options"]:
                    raise EOFError
                if answer in question["options"]:
                    break
                print("Enter one of the displayed option letters.")
            correct = answer == question["answer"]
            scores[question["domain"]][0] += int(correct)
            scores[question["domain"]][1] += 1
            print("Correct." if correct else f"Incorrect. Correct answer: {question['answer']}.")
            print(f"Explanation: {question['explanation']}")
    except (EOFError, KeyboardInterrupt):
        print("\nStopped. Only completed answers count.")
    print("\nReport by domain (completed answers):")
    for domain, (correct, total) in sorted(scores.items()):
        print(f"  {domain}: {correct}/{total} ({correct / total:.0%})")
    if not scores:
        print("  No answers completed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
