# Module 7 lab kit: Data modelling and database changes

Everything runs from the terminal on this machine. No GitHub or remote is needed.
Every block below can be pasted as is. Run each block in order, in the same terminal window.

- Repository root (where you run commands): `/Users/surendra/Desktop/Aligned_Automation/labs`
- This kit: `/Users/surendra/Desktop/Aligned_Automation/labs/module7-lab-kit`
- Needs Python 3.10 or newer and uv.
- The default database is a SQLite file (`db/dev.db`): nothing to install. To use PostgreSQL, set `DATABASE_URL` in `.env`, for example `postgresql://app:secret@localhost:5432/appdb`.

## 0. One-time setup

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PATH="$HOME/.local/bin:$PATH"
    export PYTHONPATH=src
    uv add pandas sqlalchemy alembic "psycopg[binary]"

`PYTHONPATH=src` lets Python find the `app` package without depending on the editable install (see Troubleshooting).
It lasts only for this terminal window, so paste the `cd` / `export` lines of this block again in a new window.
If `uv: command not found` still shows, add the `export PATH` line to `~/.zshrc` to keep it.

## 1. Copy in the earlier modules' code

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
    mkdir -p db

## Day 3 · Schema

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    L="/Users/surendra/Desktop/Aligned_Automation/labs"
    KIT="$L/module7-lab-kit/day3-schema/$APP/starter"
    cp "$KIT/src/app/"*.py src/app/
    cp "$KIT/check_schema.py" .

The starter `schema.py` has TODOs 2-5 (keys and rules). To skip them and use the finished version, run this and carry on:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    cp "/Users/surendra/Desktop/Aligned_Automation/labs/module7-lab-kit/day3-schema/$APP/solution/src/app/schema.py" src/app/

Build the tables and run the checker:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    uv run python -m app.schema
    uv run python check_schema.py

## Day 4 · Migrations

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    L="/Users/surendra/Desktop/Aligned_Automation/labs"
    KIT="$L/module7-lab-kit/day4-migrations/$APP/starter"
    cp "$KIT/alembic.ini" .
    rm -rf migrations && cp -r "$KIT/migrations" .
    cp "$KIT/src/app/schema.py" "$KIT/src/app/plan.py" src/app/
    cp "$KIT/check_migrations.py" .

The starter `schema.py` has TODOs 3-4 (a notes column and an index). To skip them, use the finished schema and the two example migrations, run this and carry on:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    S="/Users/surendra/Desktop/Aligned_Automation/labs/module7-lab-kit/day4-migrations/$APP/solution"
    cp "$S/src/app/schema.py" src/app/
    cp "$S/migrations/versions/"*.py migrations/versions/

If you finished the TODOs yourself, create the migrations instead of copying them (run this once for each schema change):

    uv run alembic revision --autogenerate -m "create products and items"

Create the database and run the checker:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    rm -f db/dev.db
    uv run alembic upgrade head
    uv run python -m app.load
    uv run python check_migrations.py

## Start over

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    rm -f db/dev.db

## Troubleshooting

| Message | Fix |
| --- | --- |
| `uv: command not found` | `export PATH="$HOME/.local/bin:$PATH"` |
| `No module named 'app'` | `cd /Users/surendra/Desktop/Aligned_Automation/labs` then `export PYTHONPATH=src`. macOS can mark uv's `.pth` file as hidden, and Python then ignores it |
| `Can't locate revision` or `Target database is not up to date` | Start over (delete `db/dev.db`), then run `uv run alembic upgrade head` again |
| `unable to open database file` | `mkdir -p db` |
| `No module named 'sqlalchemy'` or `'alembic'` | Run the `uv add ...` line in step 0 |

## What is in the kit

<app> is invoice, ticket, stock or contract.

| Message | Fix |
| --- | --- |
| `uv: command not found` | `export PATH="$HOME/.local/bin:$PATH"` |
| `No module named 'app'` | `cd /Users/surendra/Desktop/Aligned_Automation/labs` then `export PYTHONPATH=src`. macOS can mark uv's `.pth` file as hidden, and Python then ignores it |
| `Can't locate revision` or `Target database is not up to date` | Start over (delete `db/dev.db`), then run `uv run alembic upgrade head` again |
| `unable to open database file` | `mkdir -p db` |
| `No module named 'sqlalchemy'` or `'alembic'` | Run the `uv add ...` line in step 0 |
