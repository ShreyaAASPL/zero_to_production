# Module 2 lab kit: Shell, Git and responsible AI use

Everything here runs in a bash shell: Terminal on macOS and Linux, **Git Bash** on Windows
(installed with Git for Windows). Needs Git 2.28 or newer and Python 3.10 or newer.

## What is in the kit

| Path | Used in | What it is |
| --- | --- | --- |
| `scripts/make-shell-hunt.sh` | Lab A | Builds the shell treasure hunt in a new `shell-hunt/` folder |
| `scripts/check-hunt.sh` | Lab A | Self-check; copied into `shell-hunt/` for you |
| `scripts/make-conflict-drill.sh` | Live demo, Lab B stretch | Builds a tiny repository with a merge conflict waiting to happen |
| `app-skeleton/` | Lab B | The first files of your squad's app: README, .gitignore, .env.example, config loader, squad charter, AI usage log |

## Quick start

Lab A (alone, 10 minutes):

    cd ~
    bash path/to/module2-lab-kit/scripts/make-shell-hunt.sh
    cd shell-hunt
    cat start-here.txt

Lab B (squad, 22 minutes): follow the Lab B handout. The Driver copies everything inside
`app-skeleton/`, hidden files included, into the squad's new repository:

    cp -r path/to/module2-lab-kit/app-skeleton/. path/to/your-repo/
