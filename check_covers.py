
import os
import csv

print("\n========== COVER CHECK ==========")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
COVERS_DIR = os.path.join(BASE_DIR, "covers")
CSV_FILE = os.path.join(BASE_DIR, "stories.csv")

# Check Pillow
try:
    from PIL import Image
    print("\nPillow: INSTALLED")
except ImportError:
    print("\nPillow: NOT INSTALLED")

# Check folder
print("\nCovers folder:", COVERS_DIR)
print("Folder exists:", os.path.exists(COVERS_DIR))

if os.path.exists(COVERS_DIR):
    files = os.listdir(COVERS_DIR)
    print("\nImages found in covers folder:")

    for filename in files:
        print(" -", filename)

# Check CSV
print("\n========== CSV COVER DATA ==========")

if os.path.exists(CSV_FILE):

    with open(CSV_FILE, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            print(
                "Story:", row.get("Title"),
                "| Cover:", repr(row.get("Cover"))
            )

else:
    print("stories.csv not found")

print("\n========== CHECK COMPLETE ==========")
