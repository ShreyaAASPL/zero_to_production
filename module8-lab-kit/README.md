# Module 8 lab kit: SQL joins and reconciliation

Everything runs from the terminal on this machine. No GitHub or remote is needed.
Every block below can be pasted as is. Run each block in order, in the same terminal window.

- Repository root (where you run commands): `/Users/surendra/Desktop/Aligned_Automation/labs`
- This kit: `/Users/surendra/Desktop/Aligned_Automation/labs/module8-lab-kit`
- Needs Python 3.10 or newer and uv.
- Works on SQLite (default) and PostgreSQL through `DATABASE_URL`.

## 0. One-time setup

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PATH="$HOME/.local/bin:$PATH"
    export PYTHONPATH=src
    uv add pandas sqlalchemy alembic "psycopg[binary]"

`PYTHONPATH=src` lets Python find the `app` package without depending on the editable install (see Troubleshooting).
It lasts only for this terminal window, so paste the `cd` / `export` lines of this block again in a new window.
If `uv: command not found` still shows, add the `export PATH` line to `~/.zshrc` to keep it.

## 1. Copy in the earlier modules' code (Module 7's schema, migrations and loader)

Pick one app by changing `APP` (`stock`, `invoice`, `ticket` or `contract`). The default is `stock`.

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    L="/Users/surendra/Desktop/Aligned_Automation/labs"
    mkdir -p data src/app
    cp "$L/module2-lab-kit/app-skeleton/src/app/"{__init__,config}.py src/app/
    cp "$L/module3-lab-kit/day2-domain-model/$APP/solution/src/app/"{models,sample_data}.py src/app/
    cp "$L/module4-lab-kit/day2-file-loader/$APP/solution/src/app/"{loaders,cli}.py src/app/
    cp -r "$L/module4-lab-kit/day2-file-loader/$APP/solution/data/." data/
    cp "$L/module5-lab-kit/day3-gate1/$APP/solution/src/app/"{loaders,digest}.py src/app/
    cp "$L/module6-lab-kit/day3-sql/$APP/solution/data/"*_db.csv data/
    cp "$L/module6-lab-kit/day3-sql/$APP/solution/src/app/"{db,query}.py src/app/
    cp "$L/module7-lab-kit/day3-schema/$APP/solution/src/app/"{database,load}.py src/app/
    cp "$L/module7-lab-kit/day4-migrations/$APP/solution/src/app/"{schema,plan}.py src/app/
    cp "$L/module7-lab-kit/day4-migrations/$APP/solution/alembic.ini" .
    cp -r "$L/module7-lab-kit/day4-migrations/$APP/solution/migrations" .
    mkdir -p db
    rm -f db/dev.db

## 2. Copy the starter files

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    L="/Users/surendra/Desktop/Aligned_Automation/labs"
    KIT="$L/module8-lab-kit/day4-recon/$APP/starter"
    cp "$KIT/src/app/"*.py src/app/
    cp "$KIT/data/"*.csv data/
    mkdir -p sql && cp -r "$KIT/sql/recon" sql/
    cp "$KIT/check_recon.py" .

The starter `reconcile.py` and `sql/recon/` have TODOs. To skip them and use the finished versions, run this and carry on:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    S="/Users/surendra/Desktop/Aligned_Automation/labs/module8-lab-kit/day4-recon/$APP/solution"
    cp "$S/src/app/reconcile.py" src/app/
    cp "$S/sql/recon/"*.sql sql/recon/

## 3. Create the database, add the new table, and load it

Bring the database to Module 7's state, create the migration for the new source table (once), apply it, and load:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    uv run alembic upgrade head
    ls migrations/versions | grep -qi add_source || uv run alembic revision --autogenerate -m "add source"
    uv run alembic upgrade head
    uv run python -m app.load
    uv run python -m app.load_sources

## 4. Check your work

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    uv run python check_recon.py

It prints seven PASS or TODO lines. All seven PASS means you are done.

## 5. Start over

This deletes the database and the migration created in step 3, so step 3 can run again:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    rm -f db/dev.db migrations/versions/*add_source*.py

## Troubleshooting

| Message | Fix |
| --- | --- |
| `uv: command not found` | `export PATH="$HOME/.local/bin:$PATH"` |
| `No module named 'app'` | `cd /Users/surendra/Desktop/Aligned_Automation/labs` then `export PYTHONPATH=src`. macOS can mark uv's `.pth` file as hidden, and Python then ignores it |
| `Target database is not up to date` | `uv run alembic upgrade head`, then run the failing command again |
| `no such table` | Run step 3 again |
| A second, empty migration file | Delete it, or run step 5 and then step 3 |

## What is in the kit

<app> is invoice, ticket, stock or contract; <source> is payments, worklogs, counts or billings.

| Message | Fix |
| --- | --- |
| `uv: command not found` | `export PATH="$HOME/.local/bin:$PATH"` |
| `No module named 'app'` | `cd /Users/surendra/Desktop/Aligned_Automation/labs` then `export PYTHONPATH=src`. macOS can mark uv's `.pth` file as hidden, and Python then ignores it |
| `Target database is not up to date` | `uv run alembic upgrade head`, then run the failing command again |
| `no such table` | Run step 3 again |
| A second, empty migration file | Delete it, or run step 5 and then step 3 |
