# Module 2 lab kit: Shell, Git and responsible AI use

Everything runs from the terminal on this machine. No GitHub or remote is needed.
Every block below can be pasted as is. Run each block in order, in the same terminal window.

- Repository root (where you run commands): `/Users/surendra/Desktop/Aligned_Automation/labs`
- This kit: `/Users/surendra/Desktop/Aligned_Automation/labs/module2-lab-kit`
- Needs Python 3.10 or newer and uv.
- Needs Git 2.28 or newer. Everything is local: the Git steps use folders on this machine, not GitHub.

## Lab A · Shell treasure hunt (alone, 10 minutes)

Build the hunt in a fresh working folder, then read the first clue:

    mkdir -p "$HOME/m2-lab"
    cd "$HOME/m2-lab"
    rm -rf shell-hunt
    bash /Users/surendra/Desktop/Aligned_Automation/labs/module2-lab-kit/scripts/make-shell-hunt.sh
    cd shell-hunt
    cat start-here.txt

Follow the clues. When you have the code word, check yourself from inside `shell-hunt`:

    cd "$HOME/m2-lab/shell-hunt"
    mkdir -p answers
    echo "ORBIT-42" > answers/solved.txt
    export HUNT_CODE=ORBIT-42
    bash check-hunt.sh

The block above writes the known answer so you can see the checker pass. In the real lab, find `ORBIT-42` by following the clues instead of typing it.

## Lab B · The squad app, as a local Git repository

Create a new repository for the squad app from the skeleton. This is a local folder only:

    rm -rf "$HOME/m2-lab/squad-app"
    mkdir -p "$HOME/m2-lab/squad-app"
    cp -r /Users/surendra/Desktop/Aligned_Automation/labs/module2-lab-kit/app-skeleton/. "$HOME/m2-lab/squad-app/"
    cd "$HOME/m2-lab/squad-app"
    git init -q -b main
    git add -A
    git -c user.name="Your Name" -c user.email="you@example.com" commit -q -m "Start the squad app"
    git log --oneline

Try the first program of the app. It reads settings from `.env`:

    cd "$HOME/m2-lab/squad-app"
    cp .env.example .env
    python3 src/app/config.py

`.env` is listed in `.gitignore`, so Git will not track it. Check:

    cd "$HOME/m2-lab/squad-app"
    git status --short
    git check-ignore -v .env

## Merge conflict drill (live demo, Lab B stretch)

This builds a tiny local repository where two branches changed the same line:

    cd "$HOME/m2-lab"
    rm -rf conflict-drill
    bash /Users/surendra/Desktop/Aligned_Automation/labs/module2-lab-kit/scripts/make-conflict-drill.sh

Then resolve the conflict by hand:

    cd "$HOME/m2-lab/conflict-drill"
    git merge change-to-wednesday
    git status
    cat notes.md

Open `notes.md` in an editor, keep the line you want, delete the `<<<<<<<`, `=======` and `>>>>>>>` lines, then finish:

    cd "$HOME/m2-lab/conflict-drill"
    git add notes.md
    git -c user.name="Your Name" -c user.email="you@example.com" commit -m "Resolve meeting day conflict"
    git log --oneline --graph

## Start over

This deletes only the practice folders this README created:

    rm -rf "$HOME/m2-lab"

## Troubleshooting

| Message | Fix |
| --- | --- |
| `uv: command not found` | `export PATH="$HOME/.local/bin:$PATH"` |
| `No module named 'app'` | `cd /Users/surendra/Desktop/Aligned_Automation/labs` then `export PYTHONPATH=src`. macOS can mark uv's `.pth` file as hidden, and Python then ignores it |
| `A folder called shell-hunt already exists here` | Run `rm -rf "$HOME/m2-lab/shell-hunt"`, then build it again |
| `A folder called conflict-drill already exists here` | Run `rm -rf "$HOME/m2-lab/conflict-drill"`, then build it again |
| `Author identity unknown` | Add `git -c user.name="Your Name" -c user.email="you@example.com"` before `commit`, or set them once with `git config --global user.name ...` |
| `python3: can't open file ... config.py` | You are in the wrong folder. Run `cd "$HOME/m2-lab/squad-app"` |

## What is in the kit

| Message | Fix |
| --- | --- |
| `uv: command not found` | `export PATH="$HOME/.local/bin:$PATH"` |
| `No module named 'app'` | `cd /Users/surendra/Desktop/Aligned_Automation/labs` then `export PYTHONPATH=src`. macOS can mark uv's `.pth` file as hidden, and Python then ignores it |
| `A folder called shell-hunt already exists here` | Run `rm -rf "$HOME/m2-lab/shell-hunt"`, then build it again |
| `A folder called conflict-drill already exists here` | Run `rm -rf "$HOME/m2-lab/conflict-drill"`, then build it again |
| `Author identity unknown` | Add `git -c user.name="Your Name" -c user.email="you@example.com"` before `commit`, or set them once with `git config --global user.name ...` |
| `python3: can't open file ... config.py` | You are in the wrong folder. Run `cd "$HOME/m2-lab/squad-app"` |
