
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import shutil
import uuid
import csv

from story_manager import (
    BASE_DIR,
    COVERS_DIR,
    get_next_chapter_number,
    get_chapter_text,
    save_chapter,
    get_books
)

# ---------------- COLORS ----------------

BG = "#211D1E"
SIDEBAR = "#292324"
CARD = "#30292A"
TEXT = "#F3E9D5"
MUTED = "#B9AAA0"
PRIMARY = "#A33D55"
ACCENT = "#C18A54"
INPUT = "#393132"
WHITE = "#FFFFFF"


# ==================================================
# WRITING STUDIO
# ==================================================

def show_write_story(parent, go_home, story_to_edit=None, book_id=None):

    for widget in parent.winfo_children():
        widget.destroy()

    editing = bool(story_to_edit)

    if editing:
        book_id = story_to_edit.get("Story ID", "")
        chapter_id = story_to_edit.get("Chapter ID", "")
        chapter_number = story_to_edit.get("Chapter Number", "1")
        existing_cover = story_to_edit.get("Cover", "")
    else:
        chapter_id = ""
        chapter_number = None
        existing_cover = ""

    selected_cover = tk.StringVar(value="")

    # ---------------- LOAD BOOK DETAILS ----------------

    book = {}

    if book_id:
        book = next(
            (
                b for b in get_books()
                if b.get("Story ID") == book_id
            ),
            {}
        )

    # ---------------- HELPER ----------------

    def field_label(container, label_text):

        tk.Label(
            container,
            text=label_text,
            bg=CARD,
            fg=TEXT,
            font=("Georgia", 10)
        ).pack(anchor="w", pady=(10, 4))

    # ---------------- HEADER ----------------

    header = tk.Frame(parent, bg=BG)
    header.pack(fill="x", padx=25, pady=15)

    tk.Button(
        header,
        text="← Back",
        command=go_home,
        bg=SIDEBAR,
        fg=TEXT,
        relief="flat",
        cursor="hand2"
    ).pack(side="left")

    tk.Label(
        header,
        text="Continue Writing" if editing else "Writing Studio",
        bg=BG,
        fg=TEXT,
        font=("Georgia", 24, "bold")
    ).pack(side="left", padx=20)

    # ---------------- MAIN FRAME ----------------

    main = tk.Frame(parent, bg=BG)
    main.pack(fill="both", expand=True, padx=25, pady=10)

    # ---------------- BOOK DETAILS ----------------

    details = tk.Frame(
        main,
        bg=CARD,
        width=270,
        padx=18,
        pady=15
    )

    details.pack(side="left", fill="y", padx=(0, 15))
    details.pack_propagate(False)

    tk.Label(
        details,
        text="Book Details",
        bg=CARD,
        fg=ACCENT,
        font=("Georgia", 16, "bold")
    ).pack(anchor="w", pady=(0, 10))

    # Story title

    field_label(details, "Story Title")

    title_entry = tk.Entry(
        details,
        bg=INPUT,
        fg=TEXT,
        insertbackground=TEXT,
        relief="flat",
        font=("Georgia", 11)
    )

    title_entry.pack(fill="x", ipady=7)

    # Description

    field_label(details, "Description")

    description_entry = tk.Text(
        details,
        height=5,
        bg=INPUT,
        fg=TEXT,
        insertbackground=TEXT,
        relief="flat",
        font=("Georgia", 10),
        wrap="word"
    )

    description_entry.pack(fill="x")

    # Genre

    field_label(details, "Genre")

    genre_var = tk.StringVar(value="Romance")

    genre_box = ttk.Combobox(
        details,
        textvariable=genre_var,
        values=[
            "Romance",
            "Fantasy",
            "Drama",
            "Comedy",
            "Mystery",
            "Thriller",
            "Horror",
            "Adventure",
            "Angst",
            "Slice of Life",
            "Other"
        ],
        state="readonly"
    )

    genre_box.pack(fill="x")

    # Chapter title

    field_label(details, "Chapter Title")

    chapter_entry = tk.Entry(
        details,
        bg=INPUT,
        fg=TEXT,
        insertbackground=TEXT,
        relief="flat",
        font=("Georgia", 11)
    )

    chapter_entry.pack(fill="x", ipady=7)

    # ---------------- COVER ----------------

    cover_label = tk.Label(
        details,
        text=(
            "Existing cover: " + existing_cover
            if existing_cover
            else "No cover selected"
        ),
        bg=CARD,
        fg=MUTED,
        wraplength=220
    )

    cover_label.pack(anchor="w", pady=10)

    def choose_cover():

        path = filedialog.askopenfilename(
            title="Choose Book Cover",
            filetypes=[
                ("Image Files", "*.png *.jpg *.jpeg")
            ]
        )

        if path:
            selected_cover.set(path)

            cover_label.config(
                text=os.path.basename(path)
            )

    tk.Button(
        details,
        text="Choose Book Cover",
        command=choose_cover,
        bg=SIDEBAR,
        fg=TEXT,
        relief="flat",
        cursor="hand2"
    ).pack(fill="x", pady=5)

    # ---------------- CHAPTER EDITOR ----------------

    editor = tk.Frame(
        main,
        bg=CARD,
        padx=18,
        pady=18
    )

    editor.pack(side="right", fill="both", expand=True)

    tk.Label(
        editor,
        text="Chapter Editor",
        bg=CARD,
        fg=ACCENT,
        font=("Georgia", 16, "bold")
    ).pack(anchor="w", pady=(0, 10))

    writing_frame = tk.Frame(editor, bg=INPUT)
    writing_frame.pack(fill="both", expand=True)

    scroll = tk.Scrollbar(writing_frame)
    scroll.pack(side="right", fill="y")

    writing = tk.Text(
        writing_frame,
        bg=INPUT,
        fg=TEXT,
        insertbackground=TEXT,
        font=("Georgia", 12),
        wrap="word",
        relief="flat",
        padx=15,
        pady=15,
        undo=True,
        yscrollcommand=scroll.set
    )

    writing.pack(fill="both", expand=True)

    scroll.config(command=writing.yview)

    # ---------------- WORD COUNT ----------------

    word_label = tk.Label(
        editor,
        text="Words: 0",
        bg=CARD,
        fg=MUTED,
        font=("Georgia", 9)
    )

    word_label.pack(anchor="e", pady=7)

    def update_words(event=None):

        words = writing.get(
            "1.0",
            "end-1c"
        ).split()

        word_label.config(
            text=f"Words: {len(words)}"
        )

    writing.bind(
        "<KeyRelease>",
        update_words
    )

    # ---------------- LOAD EXISTING CHAPTER ----------------

    if editing:

        title_entry.insert(
            0,
            story_to_edit.get("Title", "")
        )

        description_entry.insert(
            "1.0",
            story_to_edit.get("Description", "")
        )

        genre_var.set(
            story_to_edit.get("Genre", "Romance")
        )

        chapter_entry.insert(
            0,
            story_to_edit.get("Chapter", "")
        )

        writing.insert(
            "1.0",
            get_chapter_text(story_to_edit)
        )

        update_words()

    elif book_id:

        title_entry.insert(
            0,
            book.get("Title", "")
        )

        description_entry.insert(
            "1.0",
            book.get("Description", "")
        )

        genre_var.set(
            book.get("Genre", "Romance")
        )

        chapter_number = get_next_chapter_number(book_id)

        existing_cover = book.get("Cover", "")

        if existing_cover:
            cover_label.config(
                text="Existing cover: " + existing_cover
            )

    else:

        chapter_number = 1

    # ---------------- CHAPTER NUMBER ----------------

    tk.Label(
        details,
        text=f"Chapter Number: {chapter_number}",
        bg=CARD,
        fg=ACCENT,
        font=("Georgia", 10, "bold")
    ).pack(anchor="w", pady=12)

    # ---------------- SAVE CHAPTER ----------------

    def save(status):

        nonlocal book_id
        nonlocal chapter_id
        nonlocal chapter_number
        nonlocal existing_cover

        title = title_entry.get().strip()

        description = description_entry.get(
            "1.0",
            "end-1c"
        ).strip()

        chapter_title = chapter_entry.get().strip()

        content = writing.get(
            "1.0",
            "end-1c"
        ).strip()

        if not title:

            messagebox.showwarning(
                "Missing Title",
                "Please enter your story title."
            )
            return

        if not chapter_title:

            messagebox.showwarning(
                "Missing Chapter",
                "Please enter your chapter title."
            )
            return

        if not content:

            messagebox.showwarning(
                "Empty Chapter",
                "Please write your chapter before saving."
            )
            return

        # Create book ID if this is a new story

        if not book_id:
            book_id = str(uuid.uuid4())

        # Handle cover

        cover = existing_cover
        cover_path = selected_cover.get()

        if cover_path:

            extension = os.path.splitext(
                cover_path
            )[1].lower()

            if extension not in [".png", ".jpg", ".jpeg"]:

                messagebox.showerror(
                    "Invalid Cover",
                    "Please select a PNG or JPG image."
                )
                return

            cover = book_id + extension

            destination = os.path.join(
                COVERS_DIR,
                cover
            )

            try:
                shutil.copy2(
                    cover_path,
                    destination
                )

            except OSError as error:

                messagebox.showerror(
                    "Cover Error",
                    str(error)
                )
                return

        # Create chapter ID if needed

        if not chapter_id:
            chapter_id = str(uuid.uuid4())

        details_data = {
            "Title": title,
            "Description": description,
            "Genre": genre_var.get(),
            "Cover": cover
        }

        try:

            save_chapter(
                book_id,
                details_data,
                chapter_id,
                chapter_number,
                chapter_title,
                content,
                status,
                cover
            )

            existing_cover = cover

            messagebox.showinfo(
                "Saved Successfully ♡",
                f"{title}\n{chapter_title}\n\nSaved as {status}!"
            )

        except (OSError, csv.Error, ValueError, KeyError) as error:

            messagebox.showerror(
                "Save Error",
                str(error)
            )

        except Exception as error:

            messagebox.showerror(
                "Unexpected Error",
                str(error)
            )

    # ---------------- BUTTONS ----------------

    buttons = tk.Frame(editor, bg=CARD)

    buttons.pack(
        side="bottom",
        fill="x",
        pady=(10, 0)
    )

    tk.Button(
        buttons,
        text="Save Draft",
        bg=ACCENT,
        fg=WHITE,
        relief="flat",
        padx=18,
        pady=9,
        cursor="hand2",
        command=lambda: save("Draft")
    ).pack(side="left", padx=(0, 8))

    tk.Button(
        buttons,
        text="Publish Chapter",
        bg=PRIMARY,
        fg=WHITE,
        relief="flat",
        padx=18,
        pady=9,
        cursor="hand2",
        command=lambda: save("Published")
    ).pack(side="left", padx=8)

    tk.Button(
        buttons,
        text="Back",
        bg=SIDEBAR,
        fg=TEXT,
        relief="flat",
        padx=18,
        pady=9,
        cursor="hand2",
        command=go_home
    ).pack(side="right")
