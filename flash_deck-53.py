# === Stage 53: Подкоманды изменения ===
# Project: FlashDeck
import argparse
import datetime
import json


def build_subparsers(sub):
    edit = sub.add_parser("edit", help="Change a card's fields")
    edit.add_argument("card_id", type=int, help="Card identifier")
    edit.add_argument("--question", help="New question text")
    edit.add_argument("--answer", help="New answer text")
    edit.add_argument("--deck", help="New deck identifier")

    delete = sub.add_parser("delete", help="Remove a card")
    delete.add_argument("card_id", type=int, help="Card identifier")

    report = sub.add_parser("report", help="Show study statistics")
    report.add_argument("--deck", help="Limit report to one deck")
    report.add_argument("--days", type=int, default=30, help="Days to look back")


def parse_date(value):
    return datetime.date.fromisoformat(value)


def apply_edit(store, card, args):
    if args.question is not None:
        card["question"] = args.question
    if args.answer is not None:
        card["answer"] = args.answer
    if args.deck is not None:
        card["deck"] = args.deck
    card["updated"] = datetime.date.today().isoformat()
    store[card["id"]] = card
