"""Domain model for the app's main record: Ticket triage.

Fill in the four TODOs, in order. After each one, run:  python check_models.py
"""
from dataclasses import dataclass
from datetime import date

VALID_STATUSES = {"new", "in_progress", "resolved"}
ATTENTION_STATUS = "new"


# TODO 1: a dataclass named Ticket with five fields, in this order:
#   ticket_id: str
#   customer: str
#   estimate_hours: float
#   opened_on: date
#   status: str, with the default value "new"
@dataclass
class Ticket:
    pass  # replace this line with the five fields


def parse_record(raw: dict) -> Ticket:
    """Turn one row of text values into one Ticket. Raise ValueError if anything is wrong."""
    # TODO 2:
    #   a) inside try: read ticket_id and customer (use .strip()), convert estimate_hours with float(...)
    #      and opened_on with date.fromisoformat(...)
    #   b) except KeyError: raise ValueError("missing field ...")
    #      except ValueError: raise ValueError("bad value ...")
    #   c) if estimate_hours is negative: raise ValueError
    #   d) status = raw.get("status", "new").strip().lower();
    #      if it is not in VALID_STATUSES: raise ValueError
    #   e) return a Ticket
    raise NotImplementedError("TODO 2")


def load_all(rows: list[dict]) -> tuple[list[Ticket], list[str]]:
    """Parse every row. Keep the good records; collect an error message for each bad row."""
    # TODO 3: a for loop over rows; try parse_record(row) and append to records;
    #         except ValueError as err: append str(err) to errors
    records: list[Ticket] = []
    errors: list[str] = []
    return records, errors


# TODO 4: write each body as ONE comprehension (or sum over a generator)
def count_by_status(records: list[Ticket]) -> dict[str, int]:
    """How many records are in each status, for every valid status (a dict comprehension)."""
    raise NotImplementedError("TODO 4a")


def needs_attention(records: list[Ticket]) -> list[str]:
    """IDs of the records whose status is ATTENTION_STATUS (a list comprehension)."""
    raise NotImplementedError("TODO 4b")


def total_value(records: list[Ticket]) -> float:
    """Sum of the estimate_hours field over all records, rounded to 2 decimals."""
    raise NotImplementedError("TODO 4c")
