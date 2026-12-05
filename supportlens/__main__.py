import argparse
import json
from dataclasses import asdict
from supportlens.triage import classify

def main() -> None:
    parser = argparse.ArgumentParser(description="Suggest an issue category")
    parser.add_argument("title")
    parser.add_argument("body", nargs="?", default="")
    args = parser.parse_args()
    try:
        result = classify(args.title, args.body)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(asdict(result), indent=2))

if __name__ == "__main__":
    main()
