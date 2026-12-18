# Module 14 lab kit: HTTP and API implementation (Python)

Everything runs from the terminal on this machine. No GitHub or remote is needed.
Every block below can be pasted as is. Run each block in order, in the same terminal window.

- Repository root (where you always run commands): `/Users/surendra/Desktop/Aligned_Automation/labs`
- This kit: `/Users/surendra/Desktop/Aligned_Automation/labs/module14-lab-kit`
- Needs Python 3.10 or newer and uv. This module has no database: the API keeps its data in memory, loaded from a CSV file.

## 0. One-time setup

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PATH="$HOME/.local/bin:$PATH"
    export PYTHONPATH=src
    uv add fastapi uvicorn httpx

`PYTHONPATH=src` lets Python find the `app` package without depending on the editable install (see Troubleshooting).
It lasts only for this terminal window, so paste the `cd` / `export` lines of this block again in a new window.
If `uv: command not found` still shows, add the `export PATH` line to `~/.zshrc` to keep it.

## 1. Copy the starter files into the repository

Pick one app by changing `APP` (`stock`, `invoice`, `ticket` or `contract`). The default is `stock`.

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    L="/Users/surendra/Desktop/Aligned_Automation/labs"
    KIT="$L/module14-lab-kit/day7-api/$APP/starter"
    mkdir -p data src/app/api docs
    cp "$L/module6-lab-kit/day3-sql/$APP/solution/data/"*_db.csv data/
    cp "$L/module2-lab-kit/app-skeleton/src/app/__init__.py" src/app/
    cp "$KIT/src/app/api/"*.py src/app/api/
    cp "$KIT/docs/api-spec-v1.md" docs/
    cp "$KIT/check_api.py" .

The starter `main.py` has six TODOs (1-4 on Day 7, 5-6 on Day 8). To skip them and use the finished version, run this and carry on:

    cp "/Users/surendra/Desktop/Aligned_Automation/labs/module14-lab-kit/day7-api/$APP/solution/src/app/api/main.py" src/app/api/

## 2. Check your work

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    uv run python check_api.py

It prints seven PASS or TODO lines. It calls the API in memory, so you do not need to start a server. All seven PASS means you are done.

## 3. Run the API for real

Start the server in the background, call it with `curl`, then stop it:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    uv run uvicorn app.api.main:app --port 8000 > /dev/null 2>&1 &
    API_PID=$!
    sleep 3
    curl -s http://127.0.0.1:8000/health; echo
    curl -s "http://127.0.0.1:8000/api/v1/stock_items?limit=2"; echo
    curl -s "http://127.0.0.1:8000/api/v1/stock_items/SKU-01"; echo
    curl -s -X POST http://127.0.0.1:8000/api/v1/stock_items -H "Content-Type: application/json" -d '{"sku":"SKU-31","product":"Notebook","quantity":12,"last_counted":"2027-01-15"}'; echo
    curl -s -X PATCH http://127.0.0.1:8000/api/v1/stock_items/SKU-31 -H "Content-Type: application/json" -d '{"status":"low"}'; echo
    curl -s -X POST http://127.0.0.1:8000/api/v1/stock_items -H "Content-Type: application/json" -d '{"sku":"BAD","product":"","quantity":-1}'; echo
    kill $API_PID

The calls above use the stock app. For another app, change `stock_items` and the field names to match `docs/api-spec-v1.md`.
The last call breaks every rule on purpose and returns a 422 error that names each field.

To explore the interactive docs, start the server in the foreground, open http://127.0.0.1:8000/docs in a browser, and press Ctrl+C when done:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    uv run uvicorn app.api.main:app --reload

## 4. Start over

The API keeps data in memory only, so stopping the server resets it. To remove the copied files:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    rm -rf src/app/api docs/api-spec-v1.md check_api.py

## Troubleshooting

| Message | Fix |
| --- | --- |
| `uv: command not found` | `export PATH="$HOME/.local/bin:$PATH"` |
| `No module named 'app'` | `cd /Users/surendra/Desktop/Aligned_Automation/labs` then `export PYTHONPATH=src`. macOS can mark uv's `.pth` file as hidden, and Python then ignores it |
| `No module named 'fastapi'` | Run the `uv add ...` line in step 0 |
| `can't open file 'check_api.py'` | You are in the wrong folder. Run `cd /Users/surendra/Desktop/Aligned_Automation/labs` |
| `FileNotFoundError: data/stock_items_db.csv` | Run step 1 again |
| `Address already in use` | An old server is still running: `pkill -f "uvicorn app.api.main"` |
| `curl: (7) Failed to connect` | The server was not ready yet. Wait a few seconds and run the `curl` lines again, or check that no error was hidden: run the server in the foreground |

## What is in the kit

`<app>` is `invoice`, `ticket`, `stock` or `contract`.

| Path | What it is |
| --- | --- |
| `demo/hello_api.py` | Live demo 1: the smallest useful FastAPI app |
| `demo/async_demo.py` | Live demo 5 (Day 8): three slow calls, one after another vs together |
| `day7-api/<app>/starter/docs/api-spec-v1.md` | The v1 spec with 10 acceptance criteria |
| `day7-api/<app>/starter/src/app/api/store.py` | The in-memory store (Module 15 replaces it with the database) |
| `day7-api/<app>/starter/src/app/api/main.py` | Models and endpoints: TODOs 1-4 on Day 7, TODOs 5-6 on Day 8 |
| `day7-api/<app>/starter/check_api.py` | Self-checker: seven PASS/TODO lines, through FastAPI's TestClient |
| `day7-api/<app>/solution/` | Finished files, for the facilitator |
