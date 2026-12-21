# Module 3 lab kit: Python values and control flow

Everything runs from the terminal on this machine. No GitHub or remote is needed.
Every block below can be pasted as is. Run each block in order, in the same terminal window.

- Repository root (where you run commands): `/Users/surendra/Desktop/Aligned_Automation/labs`
- This kit: `/Users/surendra/Desktop/Aligned_Automation/labs/module3-lab-kit`
- Needs Python 3.10 or newer and uv.

## 0. One-time setup

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PATH="$HOME/.local/bin:$PATH"
    export PYTHONPATH=src

`PYTHONPATH=src` lets Python find the `app` package without depending on the editable install (see Troubleshooting).
It lasts only for this terminal window, so paste the `cd` / `export` lines of this block again in a new window.
If `uv: command not found` still shows, add the `export PATH` line to `~/.zshrc` to keep it.

## Day 1 · Warm-up (alone, AI off)

Seven small tasks with built-in checks. Edit `warmup.py`, then run it:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    python3 /Users/surendra/Desktop/Aligned_Automation/labs/module3-lab-kit/day1-warmup/warmup.py

The facilitator's model answers run the same way:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    python3 /Users/surendra/Desktop/Aligned_Automation/labs/module3-lab-kit/day1-warmup/warmup_solution.py

## Day 2 · Domain model (squad)

Pick one app by changing `APP` (`stock`, `invoice`, `ticket` or `contract`). The default is `stock`.

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    L="/Users/surendra/Desktop/Aligned_Automation/labs"
    KIT="$L/module3-lab-kit/day2-domain-model/$APP/starter"
    mkdir -p src/app
    cp "$L/module2-lab-kit/app-skeleton/src/app/__init__.py" src/app/
    cp "$KIT/src/app/models.py" "$KIT/src/app/sample_data.py" src/app/
    cp "$KIT/check_models.py" .

The starter `models.py` has four TODOs. To skip them and use the finished version, run this and carry on:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    cp "/Users/surendra/Desktop/Aligned_Automation/labs/module3-lab-kit/day2-domain-model/$APP/solution/src/app/models.py" src/app/

### Check your work

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    python3 check_models.py

Each check turns from `[TODO]` to `[PASS]` as you finish the TODOs in `src/app/models.py`.

## Start over

This removes the files this module copied in:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    rm -f src/app/models.py src/app/sample_data.py check_models.py

## Troubleshooting

| Message | Fix |
| --- | --- |
| `uv: command not found` | `export PATH="$HOME/.local/bin:$PATH"` |
| `No module named 'app'` | `cd /Users/surendra/Desktop/Aligned_Automation/labs` then `export PYTHONPATH=src`. macOS can mark uv's `.pth` file as hidden, and Python then ignores it |
| `can't open file 'check_models.py'` | You are in the wrong folder. Run `cd /Users/surendra/Desktop/Aligned_Automation/labs` |
| `cannot import name` / `No module named 'app.models'` | Run the Day 2 copy block again |

## What is in the kit

`<app>` is the app your cohort voted for: invoice, ticket, stock or contract.

| Message | Fix |
| --- | --- |
| `uv: command not found` | `export PATH="$HOME/.local/bin:$PATH"` |
| `No module named 'app'` | `cd /Users/surendra/Desktop/Aligned_Automation/labs` then `export PYTHONPATH=src`. macOS can mark uv's `.pth` file as hidden, and Python then ignores it |
| `can't open file 'check_models.py'` | You are in the wrong folder. Run `cd /Users/surendra/Desktop/Aligned_Automation/labs` |
| `cannot import name` / `No module named 'app.models'` | Run the Day 2 copy block again |
