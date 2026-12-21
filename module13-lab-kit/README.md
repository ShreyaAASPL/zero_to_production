# Module 13 lab kit: Gate 2 · Integrated data delivery checkpoint

Everything runs from the terminal on this machine. No GitHub or remote is needed.
Every block below can be pasted as is. Run each block in order, in the same terminal window.

- Repository root: `/Users/surendra/Desktop/Aligned_Automation/labs`
- This kit: `/Users/surendra/Desktop/Aligned_Automation/labs/module13-lab-kit`
- Needs Python 3.10 or newer and uv. Part 1 uses only the Python standard library.

Gate 2 is passed when the SQL lab is 7 of 10 or more AND the squad's pipeline review is 7 of 10 or more.

## 0. One-time setup

    export PATH="$HOME/.local/bin:$PATH"

If `uv: command not found` still shows, add that line to `~/.zshrc` to keep it.
Pick your app by changing `APP` in the blocks below (`stock`, `invoice`, `ticket` or `contract`). The default is `stock`.

## Part 1 · Timed SQL lab (on your own, 15 minutes)

Copy the participant pack to a working folder. Your answers go there, so the kit stays clean:

    mkdir -p "$HOME/gate2"
    cp -R /Users/surendra/Desktop/Aligned_Automation/labs/module13-lab-kit/participant/. "$HOME/gate2/"
    cd "$HOME/gate2/gate2-sql/stock"
    ls

Read `QUESTIONS.md`, then write your six queries in `answers/q1.sql` to `answers/q6.sql`. Try a query and see your score at any time:

    cd "$HOME/gate2/gate2-sql/stock"
    uv run python run_sql.py answers/q1.sql
    uv run python grade_sql.py

At "pens down", write your result file (replace the name):

    cd "$HOME/gate2/gate2-sql/stock"
    uv run python grade_sql.py --name "Your Name"

This writes `gate2_result.json`. Allowed: your notes, your repository, the SQL cheat sheet, the SQLite or PostgreSQL docs.
Not allowed: AI assistants, or help from anyone else. To use another app, change `stock` in the `cd` line.

## Part 2 · v0.2 pipeline review (squad, 5 minutes)

The review scores the repository out of 10. It runs the Module 10, 11 and 12 checkers, the tests, a rerun of the pipeline on a scratch database, and a check of what Git tracks.
Your own `db/dev.db`, `state/` and `data/` are not touched by the rerun.

### 2a. Build the v0.2 repository (only if you do not already have Modules 2 to 12)

This copies the finished versions of Modules 2 to 12 into the repository root. It overwrites files with the same names.

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    APP=stock
    L="/Users/surendra/Desktop/Aligned_Automation/labs"
    uv add httpx pandas sqlalchemy alembic pydantic pandera "psycopg[binary]"
    uv add --dev pytest
    mkdir -p data/raw data/landing contracts src/app tools db
    cp "$L/module2-lab-kit/app-skeleton/src/app/__init__.py" "$L/module2-lab-kit/app-skeleton/src/app/config.py" src/app/
    cp "$L/module3-lab-kit/day2-domain-model/$APP/solution/src/app/"{models,sample_data}.py src/app/
    cp "$L/module5-lab-kit/day3-gate1/$APP/solution/src/app/"{loaders,digest}.py src/app/
    mkdir -p tests && cp "$L/module5-lab-kit/day3-gate1/$APP/solution/tests/"test_*.py tests/
    printf "[pytest]\ntestpaths = tests\npythonpath = src\n" > pytest.ini
    cp "$L/module6-lab-kit/day3-sql/$APP/solution/data/"*_db.csv data/
    cp "$L/module7-lab-kit/day3-schema/$APP/solution/src/app/"{database,load}.py src/app/
    cp "$L/module7-lab-kit/day4-migrations/$APP/solution/src/app/"{schema,plan}.py src/app/
    cp "$L/module7-lab-kit/day4-migrations/$APP/solution/alembic.ini" .
    cp -r "$L/module7-lab-kit/day4-migrations/$APP/solution/migrations" .
    cp "$L/module9-lab-kit/day4-clean/$APP/solution/src/app/clean.py" src/app/
    cp -r "$L/module10-lab-kit/day5-contract/$APP/solution/data/raw/." data/raw/
    cp "$L/module10-lab-kit/day5-contract/$APP/solution/src/app/"{contract,dq,ingest}.py src/app/
    cp "$L/module10-lab-kit/day5-contract/$APP/solution/contracts/"*.md contracts/
    cp "$L/module10-lab-kit/day5-contract/$APP/solution/check_contract.py" .
    cp -r "$L/module11-lab-kit/day5-ingest/$APP/solution/data/inbox" "$L/module11-lab-kit/day5-ingest/$APP/solution/data/api" data/
    cp "$L/module11-lab-kit/day5-ingest/$APP/solution/tools/mock_api.py" tools/
    cp "$L/module11-lab-kit/day5-ingest/$APP/solution/src/app/"{sources,pull}.py src/app/
    cp "$L/module11-lab-kit/day5-ingest/$APP/solution/check_ingest.py" .
    cp "$L/module12-lab-kit/day6-pipeline/$APP/solution/data/landing/"*.csv data/landing/
    cp "$L/module12-lab-kit/day6-pipeline/$APP/solution/src/app/pipeline.py" src/app/
    cp "$L/module12-lab-kit/day6-pipeline/$APP/solution/check_pipeline.py" .
    printf "data/landing/\ndata/stage/\ndata/quarantine/\nstate/\nreports/\ndb/\n.env\n" >> .gitignore

### 2b. Run the review

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    cp /Users/surendra/Desktop/Aligned_Automation/labs/module13-lab-kit/participant/review_v02.py .
    uv run python review_v02.py

It prints six lines (tests, contract and quality gate, ingestion, pipeline, reruns, hygiene) and a score out of 10. The pass mark is 7. It takes about a minute.
The "Tests" line runs `pytest` in the repository root. Block 2a writes a `pytest.ini` that limits it to `tests/`; without it pytest would also pick up the test files inside every lab kit and fail.
The "Hygiene" line checks what Git tracks, so run it inside a Git repository (`git init` if needed) and keep `state/`, `data/landing/`, `reports/`, `.env` and `*.db` out of `git add`.

## Facilitator

Never share `facilitator/`. The grader stores fingerprints of the expected results, not the answers.

Check that the model answers score 10 of 10 on a stock copy, without touching the participant pack:

    rm -rf "$HOME/gate2-check"
    mkdir -p "$HOME/gate2-check"
    cp -R /Users/surendra/Desktop/Aligned_Automation/labs/module13-lab-kit/participant/. "$HOME/gate2-check/"
    cp /Users/surendra/Desktop/Aligned_Automation/labs/module13-lab-kit/facilitator/gate2-sql/stock/answers/*.sql "$HOME/gate2-check/gate2-sql/stock/answers/"
    cd "$HOME/gate2-check/gate2-sql/stock"
    uv run python grade_sql.py

Record each participant's result in `facilitator/score_sheet.csv`:

    open /Users/surendra/Desktop/Aligned_Automation/labs/module13-lab-kit/facilitator/score_sheet.csv

Retake for the SQL lab: another app's pack (same skills, different tables). The model answers give the same results on PostgreSQL 16.

## Start over

    rm -rf "$HOME/gate2" "$HOME/gate2-check"

## Troubleshooting

| Message | Fix |
| --- | --- |
| `uv: command not found` | `export PATH="$HOME/.local/bin:$PATH"` |
| `can't open file 'grade_sql.py'` | You are in the wrong folder. Run `cd "$HOME/gate2/gate2-sql/stock"` |
| `No such file or directory: ... gate2.sql` | Run the copy block in Part 1 again |
| `The file has no query yet.` | The answer file still has only comments. Write a query below them |
| `SQL error: ...` | Read the message; it names the column or table that is wrong |
| `No module named 'app'` (Part 2) | `cd /Users/surendra/Desktop/Aligned_Automation/labs` then `export PYTHONPATH=src` |
| `check_contract.py is missing` and similar | Run block 2a again |
| `not a Git repository` | Run `git init && git add -A && git commit -m v0.2` in the repository root |

## What is in the kit

| Path | Who gets it | What it is |
| --- | --- | --- |
| `module13-participant-pack.zip` | Participants | The same files as `participant/`, ready to share |
| `participant/gate2-sql/<app>/` | Participants | QUESTIONS.md, gate2.sql (a new, unseen batch), answers/q1-q6.sql (blank), run_sql.py, grade_sql.py |
| `participant/review_v02.py` | Squads | The v0.2 pipeline review, scored out of 10 |
| `facilitator/gate2-sql/<app>/answers/` | Facilitator only | Model answers for the six questions |
| `facilitator/score_sheet.csv` | Facilitator only | One row per participant: SQL score, squad review score, Gate 2 result |
