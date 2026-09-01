import os
import re
from collections import Counter

directory = r"d:\project 2\Juice Bar & Smoothie Cafe"
html_files = [f for f in os.listdir(directory) if f.endswith(".html")]

rounded_pattern = re.compile(r'\brounded-(none|sm|md|lg|xl|2xl|3xl|full)\b')

stats = Counter()

print("--- AUDIT RESULTS FOR CORNER RADIUS USAGE ---")

for filename in html_files:
    filepath = os.path.join(directory, filename)
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    
    matches = rounded_pattern.findall(content)
    file_counter = Counter(matches)
    print(f"\nFile: {filename}")
    for k, v in file_counter.items():
        print(f"  rounded-{k}: {v}")
        stats[k] += v

print("\n--- GLOBAL CORNER RADIUS DISTRIBUTION ---")
for k, v in stats.items():
    print(f"rounded-{k}: {v}")
