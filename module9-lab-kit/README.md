# Module 9 lab kit: Python data transformation

Everything runs from the terminal on this machine. No GitHub or remote is needed.
Every block below can be pasted as is. Run each block in order, in the same terminal window.

- Repository root (where you run commands): `/Users/surendra/Desktop/Aligned_Automation/labs`
- This kit: `/Users/surendra/Desktop/Aligned_Automation/labs/module9-lab-kit`
- Needs Python 3.10 or newer and uv.

## 0. One-time setup

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PATH="$HOME/.local/bin:$PATH"
    export PYTHONPATH=src
    uv add pandas polars

`PYTHONPATH=src` lets Python find the `app` package without depending on the editable install (see Troubleshooting).
It lasts only for this terminal window, so paste the `cd` / `export` lines of this block again in a new window.
If `uv: command not found` still shows, add the `export PATH` line to `~/.zshrc` to keep it.

## Day 4 · Clean the raw export

Pick one app by changing `APP` (`stock`, `invoice`, `ticket` or `contract`). The default is `stock`.

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    L="/Users/surendra/Desktop/Aligned_Automation/labs"
    KIT="$L/module9-lab-kit/day4-clean/$APP/starter"
    mkdir -p data src/app
    cp "$L/module2-lab-kit/app-skeleton/src/app/__init__.py" src/app/
    cp -r "$KIT/data/raw" data/
    cp "$L/module6-lab-kit/day3-sql/$APP/solution/data/"*_db.csv data/
    cp "$KIT/src/app/clean.py" src/app/
    cp "$KIT/check_clean.py" .

The starter `clean.py` has TODOs 1-5. To skip them and use the finished version, run this and carry on:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    cp "/Users/surendra/Desktop/Aligned_Automation/labs/module9-lab-kit/day4-clean/$APP/solution/src/app/clean.py" src/app/

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    uv run python check_clean.py

## Day 5 · Transform into reports

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    L="/Users/surendra/Desktop/Aligned_Automation/labs"
    KIT="$L/module9-lab-kit/day5-transform/$APP/starter"
    cp "$KIT/src/app/transform.py" src/app/
    mkdir -p sql && cp -r "$KIT/sql/transform" sql/
    cp "$KIT/check_transform.py" .

The starter `transform.py` and `sql/transform/party_totals.sql` have TODOs. To skip them and use the finished version, run this and carry on:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    S="/Users/surendra/Desktop/Aligned_Automation/labs/module9-lab-kit/day5-transform/$APP/solution"
    cp "$S/src/app/transform.py" src/app/
    cp "$S/sql/transform/"*.sql sql/transform/

Clean the data, then run the checker and the transform:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    uv run python -m app.clean
    uv run python check_transform.py
    uv run python -m app.transform
    ls reports

## Start over

This deletes only what the cleaning and transform steps wrote:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    rm -rf reports data/*_clean.csv

## Troubleshooting

| Message | Fix |
| --- | --- |
| `uv: command not found` | `export PATH="$HOME/.local/bin:$PATH"` |
| `No module named 'app'` | `cd /Users/surendra/Desktop/Aligned_Automation/labs` then `export PYTHONPATH=src`. macOS can mark uv's `.pth` file as hidden, and Python then ignores it |
| `No module named 'pandas'` or `'polars'` | `uv add pandas polars` |
| `FileNotFoundError: data/raw/...` | Run the Day 4 copy block again |
| `FileNotFoundError: data/..._clean.csv` | Run `uv run python -m app.clean` first |

## What is in the kit

<app> is invoice, ticket, stock or contract.

| Message | Fix |
| --- | --- |
| `uv: command not found` | `export PATH="$HOME/.local/bin:$PATH"` |
| `No module named 'app'` | `cd /Users/surendra/Desktop/Aligned_Automation/labs` then `export PYTHONPATH=src`. macOS can mark uv's `.pth` file as hidden, and Python then ignores it |
| `No module named 'pandas'` or `'polars'` | `uv add pandas polars` |
| `FileNotFoundError: data/raw/...` | Run the Day 4 copy block again |
| `FileNotFoundError: data/..._clean.csv` | Run `uv run python -m app.clean` first |
