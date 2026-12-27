
import csv
import os
import uuid

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "stories.csv")
STORIES_DIR = os.path.join(BASE_DIR, "stories")
COVERS_DIR = os.path.join(BASE_DIR, "covers")

os.makedirs(STORIES_DIR, exist_ok=True)
os.makedirs(COVERS_DIR, exist_ok=True)

FIELDS = [
    "Story ID", "Title", "Description", "Genre",
    "Chapter", "Filename", "Status", "Cover",
    "Chapter ID", "Chapter Number"
]


# ==========================================
# LOAD AND MIGRATE CSV
# ==========================================

def load_rows():

    if not os.path.exists(CSV_FILE):
        return []

    with open(CSV_FILE, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        old_fields = reader.fieldnames or []
        rows = list(reader)

    changed = False

    for row in rows:

        for field in FIELDS:
            if field not in row:
                row[field] = ""
                changed = True

        if not row.get("Chapter ID"):
            row["Chapter ID"] = str(uuid.uuid4())
            changed = True

        if not row.get("Chapter Number"):
            row["Chapter Number"] = "1"
            changed = True

        if not row.get("Status"):
            row["Status"] = "Published"
            changed = True

    if changed or any(field not in old_fields for field in FIELDS):
        save_rows(rows)

    return rows


# ==========================================
# SAVE CSV
# ==========================================

def save_rows(rows):

    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()

        for row in rows:
            writer.writerow({
                field: row.get(field, "")
                for field in FIELDS
            })


# ==========================================
# GET ALL BOOKS
# ==========================================

def get_books():

    rows = load_rows()
    books = {}

    for row in rows:

        book_id = row.get("Story ID", "")

        if not book_id:
            continue

        if book_id not in books:
            books[book_id] = row.copy()

        else:
            # Find a cover even if the first chapter has none
            if not books[book_id].get("Cover") and row.get("Cover"):
                books[book_id]["Cover"] = row["Cover"]

            # Fill missing book details
            for field in ["Title", "Description", "Genre"]:
                if not books[book_id].get(field) and row.get(field):
                    books[book_id][field] = row[field]

    return list(books.values())


# ==========================================
# GET CHAPTERS
# ==========================================

def get_chapters(book_id):

    rows = [
        row for row in load_rows()
        if row.get("Story ID") == book_id
    ]

    def chapter_order(row):

        try:
            return int(row.get("Chapter Number", "1"))
        except ValueError:
            return 1

    return sorted(rows, key=chapter_order)


# ==========================================
# NEXT CHAPTER NUMBER
# ==========================================

def get_next_chapter_number(book_id):

    chapters = get_chapters(book_id)
    numbers = []

    for chapter in chapters:

        try:
            numbers.append(
                int(chapter.get("Chapter Number", "0"))
            )
        except ValueError:
            pass

    return max(numbers, default=0) + 1


# ==========================================
# GET CHAPTER TEXT
# ==========================================

def get_chapter_text(chapter):

    filename = os.path.basename(
        chapter.get("Filename", "")
    )

    path = os.path.join(STORIES_DIR, filename)

    if not filename or not os.path.isfile(path):
        return ""

    with open(path, "r", encoding="utf-8") as file:
        return file.read()


# ==========================================
# SAVE CHAPTER
# ==========================================

def save_chapter(
    book_id,
    book_details,
    chapter_id,
    chapter_number,
    chapter_title,
    content,
    status,
    cover=""
):

    rows = load_rows()

    if not chapter_id:
        chapter_id = str(uuid.uuid4())

    # Find an already saved cover for this book
    old_cover = ""

    for row in rows:
        if row.get("Story ID") == book_id and row.get("Cover"):
            old_cover = row["Cover"]
            break

    final_cover = (
        cover
        or book_details.get("Cover", "")
        or old_cover
    )

    filename = chapter_id + ".txt"
    path = os.path.join(STORIES_DIR, filename)

    with open(path, "w", encoding="utf-8") as file:
        file.write(content)

    new_row = {
        "Story ID": book_id,
        "Title": book_details.get("Title", ""),
        "Description": book_details.get("Description", ""),
        "Genre": book_details.get("Genre", ""),
        "Chapter": chapter_title,
        "Filename": filename,
        "Status": status,
        "Cover": final_cover,
        "Chapter ID": chapter_id,
        "Chapter Number": str(chapter_number)
    }

    existing = None

    for row in rows:
        if row.get("Chapter ID") == chapter_id:
            existing = row
            break

    if existing:
        existing.update(new_row)
    else:
        rows.append(new_row)

    # Keep shared book details and cover consistent
    for row in rows:

        if row.get("Story ID") == book_id:

            row["Title"] = book_details.get("Title", "")
            row["Description"] = book_details.get("Description", "")
            row["Genre"] = book_details.get("Genre", "")
            row["Cover"] = final_cover

    save_rows(rows)

    return chapter_id


# ==========================================
# DELETE CHAPTER
# ==========================================

def delete_chapter(chapter_id):

    rows = load_rows()
    target = None

    for row in rows:
        if row.get("Chapter ID") == chapter_id:
            target = row
            break

    if not target:
        return

    rows = [
        row for row in rows
        if row.get("Chapter ID") != chapter_id
    ]

    filename = os.path.basename(
        target.get("Filename", "")
    )

    path = os.path.join(STORIES_DIR, filename)

    if filename and os.path.isfile(path):
        os.remove(path)

    save_rows(rows)


# ==========================================
# DELETE BOOK
# ==========================================

def delete_book(book_id):

    rows = load_rows()

    removed = [
        row for row in rows
        if row.get("Story ID") == book_id
    ]

    rows = [
        row for row in rows
        if row.get("Story ID") != book_id
    ]

    for row in removed:

        filename = os.path.basename(
            row.get("Filename", "")
        )

        path = os.path.join(STORIES_DIR, filename)

        if filename and os.path.isfile(path):
            os.remove(path)

    save_rows(rows)
