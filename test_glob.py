import glob
import os

root = os.path.dirname(os.path.abspath(__file__))
pattern = os.path.join(root, "hab_root/configs/**/*.json")
print(f"Testing glob pattern: {pattern}")
files = glob.glob(pattern, recursive=True)
print(f"Found {len(files)} files.")
for f in files:
    if "Shot010" in f:
        print(f"  Found: {f}")
