# Module 10 lab kit: Data contracts and quality checks

Everything runs from the terminal on this machine. No GitHub or remote is needed.
Every block below can be pasted as is. Run each block in order, in the same terminal window.

- Repository root (where you run commands): `/Users/surendra/Desktop/Aligned_Automation/labs`
- This kit: `/Users/surendra/Desktop/Aligned_Automation/labs/module10-lab-kit`
- Needs Python 3.10 or newer and uv.

## 0. One-time setup

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PATH="$HOME/.local/bin:$PATH"
    export PYTHONPATH=src
    uv add pandas pydantic pandera

`PYTHONPATH=src` lets Python find the `app` package without depending on the editable install (see Troubleshooting).
It lasts only for this terminal window, so paste the `cd` / `export` lines of this block again in a new window.
If `uv: command not found` still shows, add the `export PATH` line to `~/.zshrc` to keep it.

## 1. Copy in earlier code (Module 9's cleaning code and Module 6's data file)

Pick one app by changing `APP` (`stock`, `invoice`, `ticket` or `contract`). The default is `stock`.

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    L="/Users/surendra/Desktop/Aligned_Automation/labs"
    mkdir -p data/raw src/app
    cp "$L/module2-lab-kit/app-skeleton/src/app/__init__.py" src/app/
    cp "$L/module9-lab-kit/day4-clean/$APP/solution/src/app/clean.py" src/app/
    cp "$L/module6-lab-kit/day3-sql/$APP/solution/data/"*_db.csv data/

## 2. Copy the starter files

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    L="/Users/surendra/Desktop/Aligned_Automation/labs"
    KIT="$L/module10-lab-kit/day5-contract/$APP/starter"
    cp -r "$KIT/data/raw/." data/raw/
    cp "$KIT/src/app/"{contract,dq,ingest}.py src/app/
    mkdir -p contracts && cp "$KIT/contracts/"*.md contracts/
    cp "$KIT/check_contract.py" .

The starter `contract.py` and `dq.py` have TODOs 1-5. To skip them and use the finished versions, run this and carry on:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    cp "/Users/surendra/Desktop/Aligned_Automation/labs/module10-lab-kit/day5-contract/$APP/solution/src/app/"{contract,dq}.py src/app/

## 3. Check your work

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    uv run python check_contract.py

It prints seven PASS or TODO lines. All seven PASS means you are done.

## 4. Run the pipeline on today's batch

The batch has 40 rows and 10 break the contract. The good rows pass, the bad ones go to quarantine, and the quality gate decides:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    uv run python -m app.ingest --as-of 2026-12-15T09:00:00

## 5. Start over

This deletes only what the ingest step wrote:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    rm -rf data/quarantine data/stage reports

## Troubleshooting

| Message | Fix |
| --- | --- |
| `uv: command not found` | `export PATH="$HOME/.local/bin:$PATH"` |
| `No module named 'app'` | `cd /Users/surendra/Desktop/Aligned_Automation/labs` then `export PYTHONPATH=src`. macOS can mark uv's `.pth` file as hidden, and Python then ignores it |
| `No module named 'pydantic'` or `'pandera'` | `uv add pandas pydantic pandera` |
| `No module named 'app.clean'` | Run step 1 again |
| `FileNotFoundError: data/raw/...` | Run step 2 again |

## What is in the kit

<app> is invoice, ticket, stock or contract.

| Message | Fix |
| --- | --- |
| `uv: command not found` | `export PATH="$HOME/.local/bin:$PATH"` |
| `No module named 'app'` | `cd /Users/surendra/Desktop/Aligned_Automation/labs` then `export PYTHONPATH=src`. macOS can mark uv's `.pth` file as hidden, and Python then ignores it |
| `No module named 'pydantic'` or `'pandera'` | `uv add pandas pydantic pandera` |
| `No module named 'app.clean'` | Run step 1 again |
| `FileNotFoundError: data/raw/...` | Run step 2 again |
