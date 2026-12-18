# Module 11 lab kit: Ingestion from files and APIs

Everything runs from the terminal on this machine. No GitHub or remote is needed.
Every block below can be pasted as is. Run each block in order, in the same terminal window.

- Repository root (where you always run commands): `/Users/surendra/Desktop/Aligned_Automation/labs`
- This kit: `/Users/surendra/Desktop/Aligned_Automation/labs/module11-lab-kit`
- Needs Python 3.10 or newer and uv.

## 0. One-time setup

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PATH="$HOME/.local/bin:$PATH"
    export PYTHONPATH=src
    uv add httpx pandas

`PYTHONPATH=src` lets Python find the `app` package without depending on the editable install (see Troubleshooting).
It lasts only for this terminal window, so paste the `cd` / `export` lines of this block again in a new window.
If `uv: command not found` still shows, add the `export PATH` line to `~/.zshrc` to keep it.

## 1. Copy the starter files into the repository

Pick one app by changing `APP` (`stock`, `invoice`, `ticket` or `contract`). The default is `stock`.

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    KIT="/Users/surendra/Desktop/Aligned_Automation/labs/module11-lab-kit/day5-ingest/$APP/starter"
    mkdir -p data src/app tools
    cp -r "$KIT/data/inbox" "$KIT/data/api" data/
    cp "$KIT/tools/mock_api.py" tools/
    cp "$KIT/src/app/sources.py" "$KIT/src/app/pull.py" src/app/
    cp "$KIT/check_ingest.py" "$KIT/.env.example" .

The starter `sources.py` has five TODOs to fill in. To skip them and use the finished version, run this and carry on:

    cp "/Users/surendra/Desktop/Aligned_Automation/labs/module11-lab-kit/day5-ingest/$APP/solution/src/app/sources.py" src/app/

## 2. Check your work

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    uv run python check_ingest.py

It prints seven PASS or TODO lines. It starts its own mock API, so you do not need to start one. All seven PASS means you are done.

## 3. Run the pulls for real

Pull the files (safe to run twice; the second run loads nothing):

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    uv run python -m app.pull files
    uv run python -m app.pull files

Pull the API, Day 5 data. This starts the mock API in the background, pulls twice, then stops it:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    export API_TOKEN=lab-token-123
    PLURAL=$(ls data/api | sed -n 's/_day5\.csv//p')
    uv run python tools/mock_api.py --data "data/api/${PLURAL}_day5.csv" > /dev/null 2>&1 &
    MOCK_PID=$!
    sleep 2
    uv run python -m app.pull api
    uv run python -m app.pull api
    kill $MOCK_PID

Expect 25 rows the first time (through one 503 and one 429, retried) and 0 rows the second time.

Day 6, new and changed records. Expect 6 rows, then 0:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    export API_TOKEN=lab-token-123
    PLURAL=$(ls data/api | sed -n 's/_day6\.csv//p')
    uv run python tools/mock_api.py --data "data/api/${PLURAL}_day6.csv" > /dev/null 2>&1 &
    MOCK_PID=$!
    sleep 2
    uv run python -m app.pull api
    uv run python -m app.pull api
    kill $MOCK_PID

Re-fetch everything, ignoring the watermark, by adding `--full` to `uv run python -m app.pull api`.

## 4. Start over

This deletes only what the pulls created (`data/landing/` and `state/`):

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    rm -rf data/landing state

## Troubleshooting

| Message | Fix |
| --- | --- |
| `uv: command not found` | `export PATH="$HOME/.local/bin:$PATH"` |
| `No module named 'app'` | `cd /Users/surendra/Desktop/Aligned_Automation/labs` then `export PYTHONPATH=src`. macOS can mark uv's `.pth` file as hidden, and Python then ignores it |
| `No module named 'pandas'` | `uv add pandas` |
| `can't open file 'check_ingest.py'` | You are in the wrong folder. Run `cd /Users/surendra/Desktop/Aligned_Automation/labs` |
| `cp: ... No such file or directory` | Re-run the block in step 1 from the top; check `APP` is spelled right and `KIT` has no stray characters |
| `API_TOKEN is not set` | `export API_TOKEN=lab-token-123` |
| `Address already in use` | An old mock API is still running: `pkill -f tools/mock_api.py` |
| `PULL FAILED` | The mock API is not running, or the token is wrong. Nothing was loaded and the watermark did not move |

## What is in the kit

`<app>` is `invoice`, `ticket`, `stock` or `contract`.

| Path | What it is |
| --- | --- |
| `day5-ingest/<app>/starter/data/inbox/` | Three daily CSV files and one resent copy under a new name |
| `day5-ingest/<app>/starter/data/api/*_day5.csv` | What the mock API serves on Day 5 (25 records) |
| `day5-ingest/<app>/starter/data/api/*_day6.csv` | Day 6: 4 changed and 2 new records |
| `day5-ingest/<app>/starter/tools/mock_api.py` | A small REST API (standard library only): token, pages, a 503 and a 429 |
| `day5-ingest/<app>/starter/src/app/sources.py` | Files (TODOs 1-2), API client (TODOs 3-4), incremental load (TODO 5, Day 6) |
| `day5-ingest/<app>/starter/src/app/pull.py` | The command line: `python -m app.pull files` or `api` |
| `day5-ingest/<app>/starter/check_ingest.py` | Self-checker: seven PASS/TODO lines |
| `day5-ingest/<app>/starter/.env.example` | The settings a real deployment would need |
| `day5-ingest/<app>/solution/` | Finished files, for the facilitator |
