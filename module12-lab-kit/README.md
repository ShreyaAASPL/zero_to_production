# Module 12 lab kit: Rerunnable pipelines and recovery

Everything runs from the terminal on this machine. No GitHub or remote is needed.
Every block below can be pasted as is. Run each block in order, in the same terminal window.

- Repository root (where you always run commands): `/Users/surendra/Desktop/Aligned_Automation/labs`
- This kit: `/Users/surendra/Desktop/Aligned_Automation/labs/module12-lab-kit`
- Needs Python 3.10 or newer and uv.
- Needs Module 11's landing data and the database code from Modules 2, 3, 5, 6 and 7. Step 1 copies those in, so you can start from a clean repository.

## 0. One-time setup

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PATH="$HOME/.local/bin:$PATH"
    export PYTHONPATH=src
    uv add httpx pandas sqlalchemy alembic "psycopg[binary]"

`PYTHONPATH=src` lets Python find the `app` package without depending on the editable install (see Troubleshooting).
It lasts only for this terminal window, so paste the `cd` / `export` lines of this block again in a new window.
If `uv: command not found` still shows, add the `export PATH` line to `~/.zshrc` to keep it.

## 1. Copy in the earlier modules' code (database, schema, migrations)

Pick one app by changing `APP` (`stock`, `invoice`, `ticket` or `contract`). The default is `stock`.
Files that already exist are overwritten with the finished versions, which is safe.

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    L="/Users/surendra/Desktop/Aligned_Automation/labs"
    mkdir -p data src/app
    cp "$L/module2-lab-kit/app-skeleton/src/app/__init__.py" "$L/module2-lab-kit/app-skeleton/src/app/config.py" src/app/
    cp "$L/module3-lab-kit/day2-domain-model/$APP/solution/src/app/models.py" src/app/
    cp "$L/module5-lab-kit/day3-gate1/$APP/solution/src/app/loaders.py" src/app/
    cp "$L/module6-lab-kit/day3-sql/$APP/solution/data/"*_db.csv data/
    cp "$L/module7-lab-kit/day3-schema/$APP/solution/src/app/"{database,load}.py src/app/
    cp "$L/module7-lab-kit/day4-migrations/$APP/solution/src/app/"{schema,plan}.py src/app/
    cp "$L/module7-lab-kit/day4-migrations/$APP/solution/alembic.ini" .
    cp -r "$L/module7-lab-kit/day4-migrations/$APP/solution/migrations" .

## 2. Copy the Module 12 starter files

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    KIT="/Users/surendra/Desktop/Aligned_Automation/labs/module12-lab-kit/day6-pipeline/$APP/starter"
    mkdir -p data/landing
    cp "$KIT/data/landing/"*.csv data/landing/
    cp "$KIT/src/app/pipeline.py" src/app/
    cp "$KIT/check_pipeline.py" .
    mkdir -p demo && cp "/Users/surendra/Desktop/Aligned_Automation/labs/module12-lab-kit/demo/plain_insert.py" demo/

This replaces `data/landing/` with Module 11's landing file for this module (57 rows).
The starter `pipeline.py` has five TODOs to fill in. To skip them and use the finished version, run this and carry on:

    cp "/Users/surendra/Desktop/Aligned_Automation/labs/module12-lab-kit/day6-pipeline/$APP/solution/src/app/pipeline.py" src/app/

## 3. Check your work

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    uv run python check_pipeline.py

It prints seven PASS or TODO lines. It uses its own scratch database, so your real one is not touched. All seven PASS means you are done.

## 4. Run it for real

Create a fresh database and load Module 7's data (this replaces the rows in `db/dev.db`):

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    mkdir -p db
    uv run alembic upgrade head && uv run python -m app.load

Run the pipeline for three days, then look at the status. Run the backfill twice: the second run must change nothing.

    uv run python -m app.pipeline backfill --start 2026-12-14 --end 2026-12-16
    uv run python -m app.pipeline backfill --start 2026-12-14 --end 2026-12-16
    uv run python -m app.pipeline status

Practise a crash and a recovery. The first command fails on purpose in the load step (exit code 1); the second resumes from the load step:

    uv run python -m app.pipeline run --date 2026-12-16 --force --fail-at load; echo "exit code: $?"
    uv run python -m app.pipeline run --date 2026-12-16; echo "exit code: $?"

Run every step again from the start by adding `--force`.

## 5. Start over

This deletes only what the pipeline created (`data/stage/`, `reports/`, `state/runs/`) and the database file:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    rm -rf data/stage reports state/runs db/dev.db

## Troubleshooting

| Message | Fix |
| --- | --- |
| `uv: command not found` | `export PATH="$HOME/.local/bin:$PATH"` |
| `No module named 'app'` | `cd /Users/surendra/Desktop/Aligned_Automation/labs` then `export PYTHONPATH=src`. macOS can mark uv's `.pth` file as hidden, and Python then ignores it |
| `No module named 'sqlalchemy'`, `'alembic'` or `'pandas'` | Run the `uv add ...` line in step 0 |
| `No module named 'app.loaders'`, `'app.schema'` and similar | Run step 1 again |
| `can't open file 'check_pipeline.py'` | You are in the wrong folder. Run `cd /Users/surendra/Desktop/Aligned_Automation/labs` |
| `unable to open database file` | `mkdir -p db` |
| `no such table` | Run `uv run alembic upgrade head && uv run python -m app.load` from step 4 |
| `cp: ... No such file or directory` | Check `APP` is spelled right and run the block again from its first line |

## What is in the kit

`<app>` is `invoice`, `ticket`, `stock` or `contract`.

| Path | What it is |
| --- | --- |
| `demo/plain_insert.py` | Live demo 1 (invoice): a plain INSERT on a rerun, then the same row upserted twice |
| `day6-pipeline/<app>/starter/data/landing/*_api.csv` | Module 11's landing file: Day 5 pulled twice, Day 6's changes, and one same-morning correction (57 rows) |
| `day6-pipeline/<app>/starter/src/app/pipeline.py` | extract, transform, load, report, with five TODOs |
| `day6-pipeline/<app>/starter/check_pipeline.py` | Self-checker: seven PASS/TODO lines (its own scratch database) |
| `day6-pipeline/<app>/solution/` | Finished files, for the facilitator |
