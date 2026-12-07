#!/usr/bin/env python3
"""Merge CSIRT KNF ai-offensive-panels IoC files into one IPv4 blocklist (one address per line).

Usage: build.py <KNF repo dir> <allowlist file> <output file>
Keeps only global IPv4, drops allowlisted networks, adds the documentation canary 198.51.100.1.
Refuses to overwrite the output when the new list is >10% smaller or above MAX_ENTRIES.
"""
import glob, ipaddress, os, re, sys

MAX_ENTRIES = 90000
CANARY = ipaddress.IPv4Address("198.51.100.1")
IP_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")

src, allow_file, out = sys.argv[1:4]
nets = []
for line in open(allow_file):
    line = line.split("#")[0].strip()
    if line:
        try:
            nets.append(ipaddress.ip_network(line, strict=False))
        except ValueError:
            pass
nets = [n for n in nets if n.version == 4]

files = sorted(glob.glob(os.path.join(src, "ai-offensive-panels", "iocs_*")))
if not files:
    sys.exit("no IoC files found")
ips = set()
for f in files:
    for m in IP_RE.findall(open(f).read()):
        try:
            ip = ipaddress.IPv4Address(m)
        except ValueError:
            continue
        if ip.is_global and not any(ip in n for n in nets):
            ips.add(ip)
ips.add(CANARY)

prev = sum(1 for _ in open(out)) if os.path.exists(out) else 0
new = len(ips)
if new > MAX_ENTRIES:
    sys.exit(f"list too big: {new} > {MAX_ENTRIES}")
if prev and new < prev * 0.9:
    sys.exit(f"list dropped {prev} -> {new}, keeping old file")
with open(out, "w") as fh:
    fh.write("\n".join(str(i) for i in sorted(ips)) + "\n")
print(f"files={len(files)} entries={new} prev={prev}")
