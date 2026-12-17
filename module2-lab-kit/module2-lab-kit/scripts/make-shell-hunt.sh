#!/usr/bin/env bash
# Creates the Lab A "shell treasure hunt" in a folder called shell-hunt/
# Usage: bash make-shell-hunt.sh            (run it from your home folder or Desktop)
set -euo pipefail

ROOT="shell-hunt"
if [ -d "$ROOT" ]; then
  echo "A folder called $ROOT already exists here. Delete or rename it first."
  exit 1
fi

mkdir -p "$ROOT/warehouse/archive/2024/q1" "$ROOT/warehouse/archive/2024/q3" \
         "$ROOT/warehouse/archive/2025/q2" "$ROOT/vault" "$ROOT/decoys"

cat > "$ROOT/start-here.txt" <<'TXT'
CLUE 1
Go into the folder called warehouse.
List EVERYTHING in it, including hidden files.
Hint: hidden files start with a dot. Try: ls -a
TXT

cat > "$ROOT/warehouse/.hidden-note.txt" <<'TXT'
CLUE 2
Somewhere under the folder "archive" is a file whose name ends in .clue
Find it without opening every folder.
Hint: find archive -name "*.clue"
TXT

for f in jan feb mar; do echo "Nothing here. Keep looking." > "$ROOT/warehouse/archive/2024/q1/$f.txt"; done
echo "Nothing here either." > "$ROOT/warehouse/archive/2025/q2/notes.txt"

cat > "$ROOT/warehouse/archive/2024/q3/box-17.clue" <<'TXT'
CLUE 3
The code word is inside shell-hunt/vault/ledger.txt
The file is long. Print ONLY the line that contains the word CODE.
Hint: grep CODE ledger.txt
TXT

{
  for i in $(seq 1 120); do echo "entry $i: stock moved, nothing to see"; done
  echo "CODE=ORBIT-42"
  for i in $(seq 121 200); do echo "entry $i: stock moved, nothing to see"; done
} > "$ROOT/vault/ledger.txt"

echo "CODE=WRONG-00 (decoy: this is not the vault)" > "$ROOT/decoys/ledger.txt"

cat > "$ROOT/vault/FINAL-STEP.txt" <<'TXT'
FINAL STEP
1. Make a folder called answers inside shell-hunt.
2. Write the code word into shell-hunt/answers/solved.txt
   Hint: echo "ORBIT-..." > ../answers/solved.txt   (use the real code)
3. Put the code word in an environment variable called HUNT_CODE.
   Hint: export HUNT_CODE=...
4. From the shell-hunt folder, run:  bash check-hunt.sh
TXT

cp "$(dirname "$0")/check-hunt.sh" "$ROOT/check-hunt.sh"
echo "Ready. Now run:  cd $ROOT  and then  cat start-here.txt"
