#!/usr/bin/env bash
# Lab A self-check. Run from inside the shell-hunt folder:  bash check-hunt.sh
pass=0
expected="ORBIT-42"

if [ -f answers/solved.txt ] && grep -q "$expected" answers/solved.txt; then
  echo "[PASS] answers/solved.txt holds the right code word"; pass=$((pass+1))
else
  echo "[TODO] answers/solved.txt is missing or does not hold the code word"
fi

if [ "${HUNT_CODE:-}" = "$expected" ]; then
  echo "[PASS] HUNT_CODE environment variable is set correctly"; pass=$((pass+1))
else
  echo "[TODO] HUNT_CODE is '${HUNT_CODE:-not set}'. Set it with: export HUNT_CODE=<code word>"
fi

if [ "$pass" -eq 2 ]; then
  echo "Treasure found. Well done!"
else
  echo "$pass of 2 checks passed. Keep going."
fi
