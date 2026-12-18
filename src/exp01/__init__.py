import argparse


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Print a greeting for a name."
    )
    parser.add_argument("name", help="name to greet")
    parser.add_argument(
        "--greeting",
        default="Hello",
        help="greeting text (default: %(default)s)",
    )
    parser.add_argument(
        "--count",
        type=int,
        default=1,
        help="number of times to print the greeting (default: %(default)s)",
    )
    args = parser.parse_args()

    if args.count < 1:
        parser.error("--count must be a positive integer")

    message = f"{args.greeting}, {args.name}!"
    for _ in range(args.count):
        print(message)
