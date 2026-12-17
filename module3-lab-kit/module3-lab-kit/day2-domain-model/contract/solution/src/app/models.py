"""Domain model for the app's main record: Contract tracker."""
from dataclasses import dataclass
from datetime import date

VALID_STATUSES = {"active", "expiring", "ended"}
ATTENTION_STATUS = "expiring"


@dataclass
class Contract:
    contract_id: str
    party: str
    value: float
    renewal_date: date
    status: str = "active"


def parse_record(raw: dict) -> Contract:
    """Turn one row of text values into one Contract. Raise ValueError if anything is wrong."""
    try:
        record_id = raw["contract_id"].strip()
        party = raw["party"].strip()
        value = float(raw["value"])
        renewal_date = date.fromisoformat(raw["renewal_date"])
    except KeyError as err:
        raise ValueError(f"missing field {err} in {raw.get('contract_id', '?')}") from err
    except ValueError as err:
        raise ValueError(f"bad value in {raw.get('contract_id', '?')}: {err}") from err

    if value < 0:
        raise ValueError(f"value cannot be negative in {record_id}")

    status = raw.get("status", "active").strip().lower()
    if status not in VALID_STATUSES:
        raise ValueError(f"unknown status '{status}' in {record_id}")

    return Contract(record_id, party, value, renewal_date, status)


def load_all(rows: list[dict]) -> tuple[list[Contract], list[str]]:
    """Parse every row. Keep the good records; collect an error message for each bad row."""
    records: list[Contract] = []
    errors: list[str] = []
    for row in rows:
        try:
            records.append(parse_record(row))
        except ValueError as err:
            errors.append(str(err))
    return records, errors


def count_by_status(records: list[Contract]) -> dict[str, int]:
    """How many records are in each status, for every valid status."""
    return {s: sum(1 for r in records if r.status == s) for s in sorted(VALID_STATUSES)}


def needs_attention(records: list[Contract]) -> list[str]:
    """IDs of the records in the attention status."""
    return [r.contract_id for r in records if r.status == ATTENTION_STATUS]


def total_value(records: list[Contract]) -> float:
    """Sum of the value field over all records, rounded to 2 decimals."""
    return round(sum(r.value for r in records), 2)
