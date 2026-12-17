"""Domain model for the app's main record: Contract tracker.

Fill in the four TODOs, in order. After each one, run:  python check_models.py
"""
from dataclasses import dataclass
from datetime import date

VALID_STATUSES = {"active", "expiring", "ended"}
ATTENTION_STATUS = "expiring"


# TODO 1: a dataclass named Contract with five fields, in this order:
#   contract_id: str
#   party: str
#   value: float
#   renewal_date: date
#   status: str, with the default value "active"
@dataclass
class Contract:
    pass  # replace this line with the five fields


def parse_record(raw: dict) -> Contract:
    """Turn one row of text values into one Contract. Raise ValueError if anything is wrong."""
    # TODO 2:
    #   a) inside try: read contract_id and party (use .strip()), convert value with float(...)
    #      and renewal_date with date.fromisoformat(...)
    #   b) except KeyError: raise ValueError("missing field ...")
    #      except ValueError: raise ValueError("bad value ...")
    #   c) if value is negative: raise ValueError
    #   d) status = raw.get("status", "active").strip().lower();
    #      if it is not in VALID_STATUSES: raise ValueError
    #   e) return a Contract
    raise NotImplementedError("TODO 2")


def load_all(rows: list[dict]) -> tuple[list[Contract], list[str]]:
    """Parse every row. Keep the good records; collect an error message for each bad row."""
    # TODO 3: a for loop over rows; try parse_record(row) and append to records;
    #         except ValueError as err: append str(err) to errors
    records: list[Contract] = []
    errors: list[str] = []
    return records, errors


# TODO 4: write each body as ONE comprehension (or sum over a generator)
def count_by_status(records: list[Contract]) -> dict[str, int]:
    """How many records are in each status, for every valid status (a dict comprehension)."""
    raise NotImplementedError("TODO 4a")


def needs_attention(records: list[Contract]) -> list[str]:
    """IDs of the records whose status is ATTENTION_STATUS (a list comprehension)."""
    raise NotImplementedError("TODO 4b")


def total_value(records: list[Contract]) -> float:
    """Sum of the value field over all records, rounded to 2 decimals."""
    raise NotImplementedError("TODO 4c")
