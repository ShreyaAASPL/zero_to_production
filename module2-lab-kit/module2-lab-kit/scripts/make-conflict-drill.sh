#!/usr/bin/env bash
# Creates a small Git repository with a merge conflict waiting to happen.
# Usage: bash make-conflict-drill.sh   then follow the printed steps.
set -euo pipefail

DIR="conflict-drill"
if [ -d "$DIR" ]; then
  echo "A folder called $DIR already exists here. Delete or rename it first."
  exit 1
fi
mkdir "$DIR" && cd "$DIR"
git init -q -b main
# Use a local identity only if none is set globally
git config user.name  >/dev/null 2>&1 || git config user.name  "Drill Learner"
git config user.email >/dev/null 2>&1 || git config user.email "learner@example.com"

printf "# Team notes\n\nMeeting day: Monday\n" > notes.md
git add notes.md && git commit -q -m "Add team notes"

git switch -q -c change-to-tuesday
sed -i.bak 's/Monday/Tuesday/' notes.md && rm -f notes.md.bak
git commit -q -am "Move meeting to Tuesday"

git switch -q main
git switch -q -c change-to-wednesday
sed -i.bak 's/Monday/Wednesday/' notes.md && rm -f notes.md.bak
git commit -q -am "Move meeting to Wednesday"

git switch -q main
git merge -q change-to-tuesday

cat <<'TXT'
Drill ready in ./conflict-drill
Both branches changed the same line. Tuesday is already merged into main.
Now run:
  cd conflict-drill
  git merge change-to-wednesday      # Git stops: CONFLICT in notes.md
  git status                         # shows notes.md as "both modified"
Then open notes.md, keep the line you want, delete the <<<<<<< ======= >>>>>>> markers,
and finish with:
  git add notes.md
  git commit -m "Resolve meeting day conflict"
  git log --oneline --graph
TXT
