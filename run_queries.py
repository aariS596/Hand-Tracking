import sqlite3

conn = sqlite3.connect("hand_tracking.db")

with open("queries.sql") as f:
    text = f.read()

for block in text.split(";"):
    block = block.strip()
    if not block:
        continue

    # Use the "-- comment" line above each query as its title
    first_line = block.splitlines()[0]
    title = first_line.lstrip("- ").strip() if first_line.startswith("--") else "Query"

    cur = conn.execute(block)
    cols = [d[0] for d in cur.description]
    rows = cur.fetchall()

    widths = [max(len(str(c)), *(len(str(r[i])) for r in rows)) if rows else len(str(c))
              for i, c in enumerate(cols)]

    print(f"\n=== {title} ===")
    print("  ".join(str(c).ljust(w) for c, w in zip(cols, widths)))
    print("  ".join("-" * w for w in widths))
    for r in rows[:20]:
        print("  ".join(str(v).ljust(w) for v, w in zip(r, widths)))

conn.close()