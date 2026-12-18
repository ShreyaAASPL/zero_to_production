# Module 15 lab kit: Persistence and access boundaries

Everything runs from the terminal on this machine. No GitHub or remote is needed.
Every block below can be pasted as is. Run each block in order, in the same terminal window.

- Repository root (where you always run commands): `/Users/surendra/Desktop/Aligned_Automation/labs`
- This kit: `/Users/surendra/Desktop/Aligned_Automation/labs/module15-lab-kit`
- Needs Python 3.10 or newer and uv.
- Needs Module 14's API and Module 7's schema, migrations and loader. Step 1 copies those in, so you can start from a clean repository.

The lab passwords are for training only: never reuse them.

## 0. One-time setup

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PATH="$HOME/.local/bin:$PATH"
    export PYTHONPATH=src
    uv add httpx pandas fastapi uvicorn sqlalchemy alembic "psycopg[binary]" pyjwt python-multipart

`PYTHONPATH=src` lets Python find the `app` package without depending on the editable install (see Troubleshooting).
It lasts only for this terminal window, so paste the `cd` / `export` lines of this block again in a new window.
If `uv: command not found` still shows, add the `export PATH` line to `~/.zshrc` to keep it.

## 1. Copy in the earlier modules' code (Module 14 API, database, schema, migrations)

Pick one app by changing `APP` (`stock`, `invoice`, `ticket` or `contract`). The default is `stock`.
Files that already exist are overwritten with the finished versions, which is safe.

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    L="/Users/surendra/Desktop/Aligned_Automation/labs"
    mkdir -p data docs src/app/api db
    cp "$L/module2-lab-kit/app-skeleton/src/app/__init__.py" "$L/module2-lab-kit/app-skeleton/src/app/config.py" src/app/
    cp "$L/module3-lab-kit/day2-domain-model/$APP/solution/src/app/"{models,sample_data}.py src/app/
    cp "$L/module5-lab-kit/day3-gate1/$APP/solution/src/app/loaders.py" src/app/
    cp "$L/module6-lab-kit/day3-sql/$APP/solution/data/"*_db.csv data/
    cp "$L/module7-lab-kit/day3-schema/$APP/solution/src/app/"{database,load}.py src/app/
    cp "$L/module7-lab-kit/day4-migrations/$APP/solution/src/app/"{schema,plan}.py src/app/
    cp "$L/module7-lab-kit/day4-migrations/$APP/solution/alembic.ini" .
    cp -r "$L/module7-lab-kit/day4-migrations/$APP/solution/migrations" .
    cp "$L/module14-lab-kit/day7-api/$APP/solution/src/app/api/"{__init__,store}.py src/app/api/
    cp "$L/module14-lab-kit/day7-api/$APP/solution/docs/api-spec-v1.md" docs/

## 2. Copy the Module 15 starter files and make the database

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    APP=stock
    KIT="/Users/surendra/Desktop/Aligned_Automation/labs/module15-lab-kit/day8-persistence/$APP/starter"
    cp "$KIT/src/app/api/"*.py src/app/api/
    mkdir -p config && cp "$KIT/config/users.json" config/
    cp "$KIT/check_access.py" "$KIT/check_api.py" .
    grep -q '^JWT_SECRET=' .env 2>/dev/null || echo "JWT_SECRET=$(python3 -c 'import secrets; print(secrets.token_hex(32))')" >> .env
    grep -q '^JWT_SECRET=' .env.example 2>/dev/null || echo "JWT_SECRET=change-me-to-64-hex-characters" >> .env.example
    grep -qx '.env' .gitignore 2>/dev/null || echo ".env" >> .gitignore
    uv run alembic upgrade head && uv run python -m app.load

This creates the database file `db/dev.db` and a private `JWT_SECRET` in `.env`. The block adds each line only once, so it is safe to run again.
The starter `repository.py` and `security.py` have five TODOs (1-3 on Day 8, 4-5 on Day 9). To skip them and use the finished versions, run this and carry on:

    cp "/Users/surendra/Desktop/Aligned_Automation/labs/module15-lab-kit/day8-persistence/$APP/solution/src/app/api/"{repository,security,main}.py src/app/api/

## 3. Check your work

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    uv run python check_access.py
    uv run python check_api.py

Each prints seven PASS or TODO lines. `check_access.py` uses its own scratch database, and neither needs a running server. All PASS means you are done.

## 4. Run the API for real

The lab users are `vera` (viewer, password `vera-pass-1`) and `cleo` (clerk, password `cleo-pass-1`).
Start the server in the background, log in, call it with and without a token, then stop it:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    uv run uvicorn app.api.main:app --port 8000 > /dev/null 2>&1 &
    API_PID=$!
    sleep 3
    echo "no token (expect 401):"
    curl -s -o /dev/null -w "%{http_code}\n" "http://127.0.0.1:8000/api/v1/stock_items?limit=1"
    VERA=$(curl -s -X POST http://127.0.0.1:8000/token -d "username=vera&password=vera-pass-1" | python3 -c 'import sys,json; print(json.load(sys.stdin)["access_token"])')
    CLEO=$(curl -s -X POST http://127.0.0.1:8000/token -d "username=cleo&password=cleo-pass-1" | python3 -c 'import sys,json; print(json.load(sys.stdin)["access_token"])')
    echo "vera reads (expect 200):"
    curl -s -o /dev/null -w "%{http_code}\n" -H "Authorization: Bearer $VERA" "http://127.0.0.1:8000/api/v1/stock_items?limit=1"
    echo "vera writes (expect 403, a viewer may not):"
    curl -s -o /dev/null -w "%{http_code}\n" -X POST -H "Authorization: Bearer $VERA" -H "Content-Type: application/json" -d '{"sku":"SKU-31","product":"Notebook","quantity":12,"last_counted":"2027-01-15"}' http://127.0.0.1:8000/api/v1/stock_items
    echo "cleo writes (expect 201):"
    curl -s -o /dev/null -w "%{http_code}\n" -X POST -H "Authorization: Bearer $CLEO" -H "Content-Type: application/json" -d '{"sku":"SKU-31","product":"Notebook","quantity":12,"last_counted":"2027-01-15"}' http://127.0.0.1:8000/api/v1/stock_items
    kill $API_PID

The calls above use the stock app. For another app, change `stock_items` and the fields to match Module 14's spec.
The new item is saved in `db/dev.db`, so it is still there after the server stops. Re-running the block then answers 409 or 422 for the same SKU, which is correct.

To explore the interactive docs, start the server in the foreground, open http://127.0.0.1:8000/docs, click "Authorize", and press Ctrl+C when done:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    uv run uvicorn app.api.main:app --reload

## 5. Start over

This deletes the database file; step 2 recreates it:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    rm -f db/dev.db

## Troubleshooting

| Message | Fix |
| --- | --- |
| `uv: command not found` | `export PATH="$HOME/.local/bin:$PATH"` |
| `No module named 'app'` | `cd /Users/surendra/Desktop/Aligned_Automation/labs` then `export PYTHONPATH=src`. macOS can mark uv's `.pth` file as hidden, and Python then ignores it |
| `No module named 'jwt'`, `'fastapi'` or `'multipart'` | Run the `uv add ...` line in step 0 |
| `No module named 'app.schema'` and similar | Run step 1 again |
| `JWT_SECRET is not set (or shorter than 32 characters)` | Run step 2 again, or: `echo "JWT_SECRET=$(python3 -c 'import secrets; print(secrets.token_hex(32))')" >> .env` |
| `no such table` | `uv run alembic upgrade head && uv run python -m app.load` |
| `unable to open database file` | `mkdir -p db` |
| `can't open file 'check_access.py'` | You are in the wrong folder. Run `cd /Users/surendra/Desktop/Aligned_Automation/labs` |
| `Address already in use` | An old server is still running: `pkill -f "uvicorn app.api.main"` |

## What is in the kit

`<app>` is `invoice`, `ticket`, `stock` or `contract`.

| Path | What it is |
| --- | --- |
| `demo/transaction_demo.py` | Live demo 2 (invoice): a new vendor and a bad invoice, both rolled back |
| `demo/injection_demo.py` | Live demo 4 (invoice): SQL glued from text vs sent as a parameter |
| `day8-persistence/<app>/starter/src/app/api/repository.py` | SqlRepository: TODOs 1-3 (get, add in one transaction, update) |
| `day8-persistence/<app>/starter/src/app/api/security.py` | Passwords, tokens and roles: TODOs 4-5 |
| `day8-persistence/<app>/starter/src/app/api/main.py` | Module 14's API plus the changes marked "# Module 15" (database, /token, roles) |
| `day8-persistence/<app>/starter/config/users.json` | Two lab users, stored as salted hashes |
| `day8-persistence/<app>/starter/check_access.py` | Self-checker: seven PASS/TODO lines (its own scratch database) |
| `day8-persistence/<app>/starter/check_api.py` | Module 14's contract checker, updated to act as a logged-in clerk |
| `day8-persistence/<app>/solution/` | Finished files, for the facilitator |
