# Module 3 lab kit: Python values and control flow

Needs Python 3.10 or newer. Run every command from a terminal (Git Bash on Windows).

| Folder | Used in | What it is |
| --- | --- | --- |
| day1-warmup/warmup.py | Day 1, Lab A (alone, AI off) | Seven small tasks on values and collections, with built-in checks |
| day1-warmup/warmup_solution.py | Facilitator | Model answers |
| day2-domain-model/<app>/starter/ | Day 2, Lab B (squads) | models.py with four TODOs, sample_data.py and check_models.py |
| day2-domain-model/<app>/solution/ | Facilitator | The finished models.py |

`<app>` is the app your cohort voted for: invoice, ticket, stock or contract.

## Day 2 quick start (Driver, in the squad repository)

    git switch main
    git fetch origin && git merge origin/main
    git switch -c feature/domain-model
    cp path/to/module3-lab-kit/day2-domain-model/<app>/starter/src/app/models.py src/app/
    cp path/to/module3-lab-kit/day2-domain-model/<app>/starter/src/app/sample_data.py src/app/
    cp path/to/module3-lab-kit/day2-domain-model/<app>/starter/check_models.py .
    python check_models.py

Each check turns from [TODO] to [PASS] as you finish the TODOs in src/app/models.py.
