# Module 5 lab kit: Testing, debugging and foundation checkpoint

Everything runs from the terminal on this machine. No GitHub or remote is needed.
Every block below can be pasted as is. Run each block in order, in the same terminal window.

- Repository root (where you run commands): `/Users/surendra/Desktop/Aligned_Automation/labs`
- This kit: `/Users/surendra/Desktop/Aligned_Automation/labs/module5-lab-kit`
- Needs Python 3.10 or newer and uv.

## 0. One-time setup

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PATH="$HOME/.local/bin:$PATH"
    export PYTHONPATH=src
    uv add --dev pytest

`PYTHONPATH=src` lets Python find the `app` package without depending on the editable install (see Troubleshooting).
It lasts only for this terminal window, so paste the `cd` / `export` lines of this block again in a new window.
If `uv: command not found` still shows, add the `export PATH` line to `~/.zshrc` to keep it.

## 1. Copy in the earlier modules' code

The tests exercise the models and loaders from Modules 3 and 4. Pick one app by changing `APP` (`stock`, `invoice`, `ticket` or `contract`). The default is `stock`.

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    L="/Users/surendra/Desktop/Aligned_Automation/labs"
    mkdir -p data src/app
    cp "$L/module2-lab-kit/app-skeleton/src/app/"{__init__,config}.py src/app/
    cp "$L/module3-lab-kit/day2-domain-model/$APP/solution/src/app/"{models,sample_data}.py src/app/
    cp "$L/module4-lab-kit/day2-file-loader/$APP/solution/src/app/"{loaders,cli}.py src/app/
    cp -r "$L/module4-lab-kit/day2-file-loader/$APP/solution/data/." data/
    printf "[pytest]\ntestpaths = tests\n" > pytest.ini

`pytest.ini` limits pytest to `tests/`. Without it pytest would also pick up the test files inside every lab kit.

## Day 2 · The test safety net (squad)

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    L="/Users/surendra/Desktop/Aligned_Automation/labs"
    KIT="$L/module5-lab-kit/day2-safety-net/$APP/starter"
    cp -r "$KIT/tests" .
    cp "$KIT/check_tests.py" .

The starter tests have TODOs. To skip them and use the finished tests, run this and carry on:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    cp "/Users/surendra/Desktop/Aligned_Automation/labs/module5-lab-kit/day2-safety-net/$APP/solution/tests/"*.py tests/

Run the tests and the checker:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    export PYTHONPATH=src
    uv run pytest -q
    uv run python check_tests.py

## Day 3 · Gate 1 (everyone, on their own laptop)

Gate 1 also checks your Git work: a branch called `gate1-<your-name>`, everything committed, and at least one commit ahead of `main`.
Your main repository has many untracked files, so this block builds a small separate local repository for Gate 1 in `$HOME/gate1-work`. It is a folder on this machine, not GitHub.

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    L="/Users/surendra/Desktop/Aligned_Automation/labs"
    GATE="$HOME/gate1-work"
    rm -rf "$GATE" && mkdir -p "$GATE/data" "$GATE/src/app" "$GATE/tests"
    cp "$L/pyproject.toml" "$L/.python-version" "$GATE/"
    cd "$GATE"
    git init -q -b main
    printf ".venv/\n__pycache__/\n.pytest_cache/\nreports/\n" > .gitignore
    printf "[pytest]\ntestpaths = tests\n" > pytest.ini
    cp "$L/module2-lab-kit/app-skeleton/src/app/"{__init__,config}.py src/app/
    cp "$L/module3-lab-kit/day2-domain-model/$APP/solution/src/app/"{models,sample_data}.py src/app/
    cp "$L/module4-lab-kit/day2-file-loader/$APP/solution/src/app/"{loaders,cli}.py src/app/
    cp -r "$L/module4-lab-kit/day2-file-loader/$APP/solution/data/." data/
    export PYTHONPATH=src
    uv sync -q
    git add -A
    git -c user.name="Your Name" -c user.email="you@example.com" commit -q -m "Baseline from Modules 3 and 4"
    git switch -q -c gate1-your-name

Copy the Gate 1 starter files. The starter `digest.py` has 3 hidden bugs and `loaders.py` has logging TODOs:

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    APP=stock
    L="/Users/surendra/Desktop/Aligned_Automation/labs"
    GATE="$HOME/gate1-work"
    KIT="$L/module5-lab-kit/day3-gate1/$APP/starter"
    cd "$GATE"
    cp "$KIT/src/app/digest.py" "$KIT/src/app/loaders.py" "$KIT/src/app/cli.py" src/app/
    cp "$KIT/tests/test_digest.py" "$KIT/tests/test_logging.py" tests/
    cp "$KIT/check_gate1.py" .

To skip fixing them and use the finished files, run this and carry on:

    GATE="$HOME/gate1-work"
    cd "$GATE"
    APP=stock
    cp "/Users/surendra/Desktop/Aligned_Automation/labs/module5-lab-kit/day3-gate1/$APP/solution/src/app/"{digest,loaders}.py src/app/

Commit your work, then run the checker. It prints PASS or TODO for seven steps and a final "N of 7 checks passed":

    GATE="$HOME/gate1-work"
    cd "$GATE"
    export PYTHONPATH=src
    git add -A
    git -c user.name="Your Name" -c user.email="you@example.com" commit -q -m "Gate 1: fix digest bugs and add logging"
    uv run python check_gate1.py

## Start over

    cd /Users/surendra/Desktop/Aligned_Automation/labs
    rm -rf tests check_tests.py pytest.ini "$HOME/gate1-work"

## Troubleshooting

| Message | Fix |
| --- | --- |
| `uv: command not found` | `export PATH="$HOME/.local/bin:$PATH"` |
| `No module named 'app'` | `cd /Users/surendra/Desktop/Aligned_Automation/labs` then `export PYTHONPATH=src`. macOS can mark uv's `.pth` file as hidden, and Python then ignores it |
| `No module named 'pytest'` | `uv add --dev pytest` |
| `No module named 'app.models'` and similar | Run step 1 again |
| 25 or more errors from pytest | Run from the repository root and keep `pytest.ini` (it limits pytest to `tests/`) |

## What is in the kit

<app> is invoice, ticket, stock or contract: the app your cohort voted for.

| Message | Fix |
| --- | --- |
| `uv: command not found` | `export PATH="$HOME/.local/bin:$PATH"` |
| `No module named 'app'` | `cd /Users/surendra/Desktop/Aligned_Automation/labs` then `export PYTHONPATH=src`. macOS can mark uv's `.pth` file as hidden, and Python then ignores it |
| `No module named 'pytest'` | `uv add --dev pytest` |
| `No module named 'app.models'` and similar | Run step 1 again |
| 25 or more errors from pytest | Run from the repository root and keep `pytest.ini` (it limits pytest to `tests/`) |
