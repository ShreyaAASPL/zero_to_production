# Module 6 lab kit: SQL retrieval and aggregation

Everything runs from the terminal on this machine. No GitHub or remote is needed.
Every block below can be pasted as is. Run each block in order, in the same terminal window.

- Repository root (where you run commands): `/Users/surendra/Desktop/Aligned_Automation/labs`
- This kit: `/Users/surendra/Desktop/Aligned_Automation/labs/module6-lab-kit`
- Needs Python 3.10 or newer and uv.
- SQLite is built into Python, so there is nothing else to install.

## 0. One-time setup

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PATH="$HOME/.local/bin:$PATH"
    export PYTHONPATH=src
    uv add pandas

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

## 2. Copy the starter files

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    L="/Users/surendra/Desktop/Aligned_Automation/labs"
    KIT="$L/module6-lab-kit/day3-sql/$APP/starter"
    cp "$KIT/data/"*_db.csv data/
    cp "$KIT/src/app/db.py" "$KIT/src/app/query.py" src/app/
    cp -r "$KIT/sql" .
    cp "$KIT/check_sql.py" .
    grep -qx 'db/' .gitignore 2>/dev/null || echo "db/" >> .gitignore

The six `sql/q*.sql` files each have a TODO. To skip them and use the finished answers, run this and carry on:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    cp "/Users/surendra/Desktop/Aligned_Automation/labs/module6-lab-kit/day3-sql/$APP/solution/sql/"q[1-6]*.sql sql/

## 3. Try a query

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    TABLE=$(basename "$(ls data/*_db.csv | head -1)" _db.csv)
    uv run python -m app.query "SELECT COUNT(*) FROM $TABLE"
    for f in sql/q[1-6]*.sql; do echo "== $f"; uv run python -m app.query "$f"; done

## 4. Check your work

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    uv run python check_sql.py

It prints seven PASS or TODO lines. The database is rebuilt from the data file every time, so it is always fresh.

## 5. Start over

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    rm -rf db

## Troubleshooting

| Message | Fix |
| --- | --- |
| `uv: command not found` | `export PATH="$HOME/.local/bin:$PATH"` |
| `No module named 'app'` | `cd /Users/surendra/Desktop/Aligned_Automation/labs` then `export PYTHONPATH=src`. macOS can mark uv's `.pth` file as hidden, and Python then ignores it |
| `no such table` | Run step 2 again; the table is built from `data/*_db.csv` |
| `can't open file 'check_sql.py'` | You are in the wrong folder. Run `cd /Users/surendra/Desktop/Aligned_Automation/labs` |
| `No module named 'app.loaders'` | Run step 1 again |

## What is in the kit

<app> is invoice, ticket, stock or contract: the app your cohort voted for.

| Message | Fix |
| --- | --- |
| `uv: command not found` | `export PATH="$HOME/.local/bin:$PATH"` |
| `No module named 'app'` | `cd /Users/surendra/Desktop/Aligned_Automation/labs` then `export PYTHONPATH=src`. macOS can mark uv's `.pth` file as hidden, and Python then ignores it |
| `no such table` | Run step 2 again; the table is built from `data/*_db.csv` |
| `can't open file 'check_sql.py'` | You are in the wrong folder. Run `cd /Users/surendra/Desktop/Aligned_Automation/labs` |
| `No module named 'app.loaders'` | Run step 1 again |
