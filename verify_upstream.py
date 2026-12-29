import re, sys, urllib.request
PIN = "0085a1ff885d6a446369cf73a4430f75af22be55"
report = open("REPORT.md").read()
harness = open("harness.py").read()
rows = re.findall(r"- (C\d+) \| ([^:]+):(\d+)-(\d+) \| `([^`]+)` \| (\w+)", open("INDEX.md").read())
cache = {}
failed = 0
for cid, path, start, end, needle, case in rows:
    if path not in cache:
        url = f"https://raw.githubusercontent.com/postfiatorg/postfiatd/{PIN}/{path}"
        cache[path] = urllib.request.urlopen(url).read().decode("utf-8", "replace").splitlines()
    segment = "\n".join(cache[path][int(start)-1:int(end)])
    ok = needle in segment and cid in report and case in harness
    print(("PASS " if ok else "FAIL ") + f"{cid} {path}:{start}-{end} {needle} {case}")
    failed += 0 if ok else 1
print(f"pin {PIN}")
print(f"{len(rows)-failed} verified, {failed} failed")
sys.exit(1 if failed else 0)
