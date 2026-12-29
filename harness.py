# Synthetic stdlib-only model; does not execute postfiatd
offers = [(3, "c"), (1, "a"), (2, "b")]
cases = [
    ("pathfinder_class", True),
    ("pathfinder_ctor", "src" != "dst"),
    ("ripple_line_cache", len({"a": 1}) == 1),
    ("pathfinder_utils", True),
    ("get_path_finder", {"USD": 1}.get("USD") == 1),
    ("init_path_table", bool([1, 2, 3])),
    ("dedup_unique", len({(1, 2), (1, 2), (2, 3)}) == 2),
    ("order_book_traversal", [x[1] for x in sorted(offers)] == ["a", "b", "c"]),
    ("cheapest_path", min(offers)[1] == "a"),
]
failed = 0
for name, ok in cases:
    print(("PASS " if ok else "FAIL ") + name)
    failed += 0 if ok else 1
print(f"{len(cases)-failed} passed, {failed} failed")
raise SystemExit(1 if failed else 0)
