import argparse
import logging
import sys

def get_greeting(name: str) -> str:
    """Generates a greeting message."""
    return f"Hello, {name}!"

def setup_logging(verbose: bool) -> None:
    """Sets up basic logging configuration."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(level=level, format="%(levelname)s: %(message)s")

def main() -> None:
    """Main entry point for the hello-world application."""
    parser = argparse.ArgumentParser(description="A professional Hello World application.")
    parser.add_argument(
        "--name",
        type=str,
        default="World",
        help="The name of the person to greet (default: World)"
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose logging output"
    )

    args = parser.parse_args()

    setup_logging(args.verbose)

    logging.debug("Starting application...")

    greeting = get_greeting(args.name)
    print(greeting)

    logging.debug("Application finished.")

if __name__ == "__main__":
    main()
