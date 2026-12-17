"""Domain model for the app's main record: Invoice matching.

Fill in the four TODOs, in order. After each one, run:  python check_models.py
"""
from dataclasses import dataclass
from datetime import date

VALID_STATUSES = {"open", "matched", "exception"}
ATTENTION_STATUS = "exception"


# TODO 1: a dataclass named Invoice with five fields, in this order:
#   invoice_id: str
#   vendor: str
#   amount: float
#   due_date: date
#   status: str, with the default value "open"
@dataclass
class Invoice:
    pass  # replace this line with the five fields


def parse_record(raw: dict) -> Invoice:
    """Turn one row of text values into one Invoice. Raise ValueError if anything is wrong."""
    # TODO 2:
    #   a) inside try: read invoice_id and vendor (use .strip()), convert amount with float(...)
    #      and due_date with date.fromisoformat(...)
    #   b) except KeyError: raise ValueError("missing field ...")
    #      except ValueError: raise ValueError("bad value ...")
    #   c) if amount is negative: raise ValueError
    #   d) status = raw.get("status", "open").strip().lower();
    #      if it is not in VALID_STATUSES: raise ValueError
    #   e) return a Invoice
    raise NotImplementedError("TODO 2")


def load_all(rows: list[dict]) -> tuple[list[Invoice], list[str]]:
    """Parse every row. Keep the good records; collect an error message for each bad row."""
    # TODO 3: a for loop over rows; try parse_record(row) and append to records;
    #         except ValueError as err: append str(err) to errors
    records: list[Invoice] = []
    errors: list[str] = []
    return records, errors


# TODO 4: write each body as ONE comprehension (or sum over a generator)
def count_by_status(records: list[Invoice]) -> dict[str, int]:
    """How many records are in each status, for every valid status (a dict comprehension)."""
    raise NotImplementedError("TODO 4a")


def needs_attention(records: list[Invoice]) -> list[str]:
    """IDs of the records whose status is ATTENTION_STATUS (a list comprehension)."""
    raise NotImplementedError("TODO 4b")


def total_value(records: list[Invoice]) -> float:
    """Sum of the amount field over all records, rounded to 2 decimals."""
    raise NotImplementedError("TODO 4c")
