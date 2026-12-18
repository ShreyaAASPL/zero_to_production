# Module 4 lab kit: Functions, modules and file handling

Everything runs from the terminal on this machine. No GitHub or remote is needed.
Every block below can be pasted as is. Run each block in order, in the same terminal window.

- Repository root (where you run commands): `/Users/surendra/Desktop/Aligned_Automation/labs`
- This kit: `/Users/surendra/Desktop/Aligned_Automation/labs/module4-lab-kit`
- Needs Python 3.10 or newer and uv.

## 0. One-time setup

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PATH="$HOME/.local/bin:$PATH"
    export PYTHONPATH=src
    uv add --dev pytest

`PYTHONPATH=src` lets Python find the `app` package without depending on the editable install (see Troubleshooting).
It lasts only for this terminal window, so paste the `cd` / `export` lines of this block again in a new window.
If `uv: command not found` still shows, add the `export PATH` line to `~/.zshrc` to keep it.

## 1. Copy the starter files into the repository

Pick one app by changing `APP` (`stock`, `invoice`, `ticket` or `contract`). The default is `stock`.

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    L="/Users/surendra/Desktop/Aligned_Automation/labs"
    KIT="$L/module4-lab-kit/day2-file-loader/$APP/starter"
    mkdir -p data src/app
    cp "$L/module2-lab-kit/app-skeleton/src/app/"{__init__,config}.py src/app/
    cp "$L/module3-lab-kit/day2-domain-model/$APP/solution/src/app/"{models,sample_data}.py src/app/
    cp -r "$KIT/data/." data/
    cp "$KIT/src/app/loaders.py" "$KIT/src/app/cli.py" src/app/
    cp "$KIT/check_loaders.py" .

The kit's own `pyproject.toml` is not copied, because it would replace your project's file. `uv add --dev pytest` in step 0 covers what it needs.
The starter `loaders.py` has TODOs. To skip them and use the finished version, run this and carry on:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    cp "/Users/surendra/Desktop/Aligned_Automation/labs/module4-lab-kit/day2-file-loader/$APP/solution/src/app/loaders.py" src/app/

## 2. Check your work

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    uv run python check_loaders.py

It prints seven PASS or TODO lines. All seven PASS means you are done.

## 3. Run the loader on the data file

This loads the sample file and writes a summary:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    APP=stock
    DATA=$(basename "$(ls "/Users/surendra/Desktop/Aligned_Automation/labs/module4-lab-kit/day2-file-loader/$APP/starter/data/"*.csv | head -1)")
    mkdir -p reports
    uv run python -m app.cli "data/$DATA" reports/summary.json
    cat reports/summary.json

## 4. Start over

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    rm -rf reports

## Troubleshooting

| Message | Fix |
| --- | --- |
| `uv: command not found` | `export PATH="$HOME/.local/bin:$PATH"` |
| `No module named 'app'` | `cd /Users/surendra/Desktop/Aligned_Automation/labs` then `export PYTHONPATH=src`. macOS can mark uv's `.pth` file as hidden, and Python then ignores it |
| `No module named 'pytest'` | `uv add --dev pytest` |
| `can't open file 'check_loaders.py'` | You are in the wrong folder. Run `cd /Users/surendra/Desktop/Aligned_Automation/labs` |
| `FileNotFoundError: data/...` | Run step 1 again |

## What is in the kit

<app> is invoice, ticket, stock or contract: the app your cohort voted for.

| Message | Fix |
| --- | --- |
| `uv: command not found` | `export PATH="$HOME/.local/bin:$PATH"` |
| `No module named 'app'` | `cd /Users/surendra/Desktop/Aligned_Automation/labs` then `export PYTHONPATH=src`. macOS can mark uv's `.pth` file as hidden, and Python then ignores it |
| `No module named 'pytest'` | `uv add --dev pytest` |
| `can't open file 'check_loaders.py'` | You are in the wrong folder. Run `cd /Users/surendra/Desktop/Aligned_Automation/labs` |
| `FileNotFoundError: data/...` | Run step 1 again |
