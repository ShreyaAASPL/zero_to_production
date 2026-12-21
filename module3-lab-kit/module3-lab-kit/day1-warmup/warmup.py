"""Module 3, Day 1 warm-up: values and collections.  AI off for this one.

Fill in each TODO line (replace the ... with your answer), save, then run:  python warmup.py
Run it after every task: each check turns from TODO to PASS.
"""

# Task 1: a list called prices holding these four numbers: 120.5, 80, 45.25, 300
prices = [120.5, 80, 45.25, 300]

# Task 2: the total of prices (use the built-in sum)
total = sum(prices)

# Task 3: a dict called stock: "pen" -> 40, "paper" -> 500, "stapler" -> 3
stock = {"pen": 40, "paper": 500, "stapler": 3}

# Task 4: how many staplers are in stock? Read it from the dict (don't type 3)
staplers = stock["stapler"]

# Task 5: the UNIQUE tags in this list, as a set
tags_list = ["urgent", "billing", "urgent", "login", "billing"]
unique_tags = set(tags_list)

# Task 6: a tuple called point holding 12 and 7, then unpack it into x and y on one line
point = (12, 7)
x, y = point   # replace this line: unpack point into x and y

# Task 7: True if total is more than 500, otherwise False (use a comparison, not if)
is_big_order = total > 500


# ---------------- checks: do not edit below this line ----------------
def check(n, ok, hint):
    print(f"[{'PASS' if ok else 'TODO'}] Task {n}" + ("" if ok else f": {hint}"))
    return ok

results = [
    check(1, isinstance(prices, list) and prices == [120.5, 80, 45.25, 300], "prices should be a list of the four numbers"),
    check(2, total == 545.75, "use sum(prices)"),
    check(3, stock == {"pen": 40, "paper": 500, "stapler": 3}, "a dict uses { key: value, ... }"),
    check(4, staplers == 3 and isinstance(staplers, int), 'read it with stock["stapler"]'),
    check(5, unique_tags == {"urgent", "billing", "login"}, "set(tags_list) removes duplicates"),
    check(6, point == (12, 7) and (x, y) == (12, 7), "point = (12, 7) then x, y = point"),
    check(7, is_big_order is True, "a comparison like total > 500 gives True or False"),
]
print(f"\n{sum(results)} of {len(results)} tasks done.")
