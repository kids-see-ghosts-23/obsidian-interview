"""Allow `python -m job_prep_cli` to run the CLI."""

from .cli import app

if __name__ == "__main__":
    app()
