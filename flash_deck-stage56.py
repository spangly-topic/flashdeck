# === Stage 56: Алиасы команд ===
# Project: FlashDeck
import argparse
import datetime
import json
import os
import re


class Deck:
    def __init__(self, name, cards=None):
        self.name = name
        self.cards = cards if cards is not None else []

    def add_card(self, question, answer):
        self.cards.append({"question": question, "answer": answer,
                           "last_review": None, "interval": 0})

    def due_cards(self):
        return [c for c in self.cards if c["last_review"] is None
                or c["interval"] <= 0]


def load_decks(path):
    if not os.path.exists(path):
        return {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_decks(decks, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(decks, f, ensure_ascii=False, indent=2)


def find_by_alias(decks, alias):
    for deck in decks.values():
        if deck["name"].lower() == alias.lower():
            return deck
    return None


def resolve_alias(decks, token):
    if token in decks:
        return token
    return find_by_alias(decks, token)


def parse_interval(token):
    match = re.fullmatch(r"(\d+)d", token)
    if match:
        return int(match.group(1))
    match = re.fullmatch(r"(\d+)w", token)
    if match:
        return int(match.group(1)) * 7
    return 0


def schedule_review(card, interval):
    card["last_review"] = datetime.date.today().isoformat()
    card["interval"] = interval
    card["due"] = False


def next_review(card):
    if not card["last_review"]:
        return datetime.date.today()
    last = datetime.date.fromisoformat(card["last_review"])
    return last + datetime.timedelta(days=card["interval"])


def add_card(args):
    decks = load_decks(args.data)
    deck = resolve_alias(decks, args.deck)
    if deck is None:
        print(f"unknown deck: {args.deck}")
        return 1
    schedule_review(decks[deck], 0)
    save_decks(decks, args.data)
    print(f"added card to deck {deck}")


def study(args):
    decks = load_decks(args.data)
    deck = resolve_alias(decks, args.deck)
    if deck is None:
        print(f"unknown deck: {args.deck}")
        return 1
    due = [c for c in decks[deck]["cards"] if c["due"]]
    print(f"{len(due)} cards due in {deck}")
    for card in due:
        print(f"\nQ: {card['question']}")
        if args.answer:
            print(f"A: {card['answer']}")
            interval = parse_interval(args.interval)
            schedule_review(decks[deck], interval)
            print(f"reviewed with interval {args.interval}")
    save_decks(decks, args.data)
    return 0


def stats(args):
    decks = load_decks(args.data)
    total = sum(len(d["cards"]) for d in decks.values())
    reviewed = sum(1 for d in decks.values() for c in d["cards"]
                   if c["last_review"])
    print(f"decks: {len(decks)}, cards: {total}, reviewed: {reviewed}")


def build_parser():
    parser = argparse.ArgumentParser(prog="flashdeck")
    sub = parser.add_subparsers(dest="command")

    p_add = sub.add_parser("add")
    p_add.add_argument("deck")
    p_add.add_argument("question")
    p_add.add_argument("answer")
    p_add.add_argument("--data", default="decks.json")

    p_study = sub.add_parser("study")
    p_study.add_argument("deck")
    p_study.add_argument("--data", default="decks.json")
    p_study.add_argument("--answer", action="store_true")
    p_study.add_argument("--interval", default="0d")

    p_stats = sub.add_parser("stats")
    p_stats.add_argument("--data", default="decks.json")

    return parser


def main():
    args = build_parser().parse_args()
    commands = {"add": add_card, "study": study, "stats": stats}
    return commands[args.command](args)


if __name__ == "__main__":
    raise SystemExit(main())
