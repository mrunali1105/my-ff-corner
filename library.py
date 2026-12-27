
import tkinter as tk
from tkinter import messagebox
import csv
import os

# ---------------- COLORS ----------------

PINK = "#F8DCEB"
DARK_PINK = "#D77FAE"
LAVENDER = "#E9E1FA"
CREAM = "#FFF9F0"
WHITE = "#FFFFFF"
TEXT = "#70566A"
LIGHT_TEXT = "#A58A9D"

# ---------------- FILE PATHS ----------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "stories.csv")
STORIES_DIR = os.path.join(BASE_DIR, "stories")


# ---------------- LIBRARY PAGE ----------------

def show_library(parent, go_home):

    # Clear old page
    for widget in parent.winfo_children():
        widget.destroy()

    parent.configure(bg=CREAM)

    # ---------------- HEADER ----------------

    header = tk.Frame(parent, bg=PINK)
    header.pack(fill="x")

    tk.Label(
        header,
        text="🎀 My FF Corner ♡",
        font=("Georgia", 21, "bold"),
        bg=PINK,
        fg=DARK_PINK
    ).pack(side="left", padx=25, pady=15)

    tk.Button(
        header,
        text="← Home",
        font=("Arial", 11),
        bg=LAVENDER,
        fg=TEXT,
        relief="flat",
        cursor="hand2",
        command=go_home
    ).pack(side="right", padx=25, pady=15)

    # ---------------- PAGE TITLE ----------------

    tk.Label(
        parent,
        text="📚 My Little Library",
        font=("Georgia", 24, "bold"),
        bg=CREAM,
        fg=TEXT
    ).pack(anchor="w", padx=30, pady=(20, 5))

    tk.Label(
        parent,
        text="A little bookshelf filled with your imagination. ♡",
        font=("Arial", 10),
        bg=CREAM,
        fg=LIGHT_TEXT
    ).pack(anchor="w", padx=30)

    # ---------------- SEARCH BAR ----------------

    search_frame = tk.Frame(parent, bg=CREAM)
    search_frame.pack(fill="x", padx=30, pady=20)

    search_entry = tk.Entry(
        search_frame,
        font=("Arial", 11),
        bg=WHITE,
        fg=TEXT,
        relief="flat"
    )
    search_entry.pack(
        side="left",
        fill="x",
        expand=True,
        ipady=10
    )

    search_entry.insert(0, "Search your stories...")

    # ---------------- STORY COUNT ----------------

    count_label = tk.Label(
        parent,
        text="Your Stories ♡",
        font=("Georgia", 17, "bold"),
        bg=CREAM,
        fg=TEXT
    )
    count_label.pack(anchor="w", padx=30, pady=5)

    # ---------------- SCROLLABLE AREA ----------------

    container = tk.Frame(parent, bg=CREAM)
    container.pack(
        fill="both",
        expand=True,
        padx=30,
        pady=10
    )

    canvas = tk.Canvas(
        container,
        bg=CREAM,
        highlightthickness=0
    )

    scrollbar = tk.Scrollbar(
        container,
        orient="vertical",
        command=canvas.yview
    )

    story_frame = tk.Frame(canvas, bg=CREAM)

    window_id = canvas.create_window(
        (0, 0),
        window=story_frame,
        anchor="nw"
    )

    canvas.configure(
        yscrollcommand=scrollbar.set
    )

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    story_frame.bind(
        "<Configure>",
        lambda event: canvas.configure(
            scrollregion=canvas.bbox("all")
        )
    )

    canvas.bind(
        "<Configure>",
        lambda event: canvas.itemconfig(
            window_id,
            width=event.width
        )
    )

    # ---------------- READ STORY ----------------

    def read_story(story):

        filepath = os.path.join(
            STORIES_DIR,
            story["Filename"]
        )

        if not os.path.isfile(filepath):
            messagebox.showerror(
                "Story Not Found",
                "The story text file is missing!"
            )
            return

        try:
            with open(
                filepath,
                "r",
                encoding="utf-8"
            ) as file:
                content = file.read()

        except OSError as error:
            messagebox.showerror(
                "Error",
                str(error)
            )
            return

        reader = tk.Toplevel(parent)
        reader.title(story["Title"])
        reader.geometry("750x600")
        reader.configure(bg=CREAM)

        tk.Label(
            reader,
            text="📖 " + story["Title"],
            font=("Georgia", 21, "bold"),
            bg=PINK,
            fg=DARK_PINK
        ).pack(fill="x", pady=15)

        tk.Label(
            reader,
            text=story["Chapter"],
            font=("Georgia", 14, "bold"),
            bg=CREAM,
            fg=TEXT
        ).pack(pady=10)

        text_area = tk.Text(
            reader,
            font=("Georgia", 12),
            bg=WHITE,
            fg=TEXT,
            wrap="word",
            padx=20,
            pady=20,
            relief="flat"
        )

        text_area.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        text_area.insert("1.0", content)
        text_area.config(state="disabled")

        tk.Button(
            reader,
            text="Close ♡",
            bg=DARK_PINK,
            fg=WHITE,
            relief="flat",
            padx=25,
            pady=10,
            command=reader.destroy
        ).pack(pady=10)

    # ---------------- DELETE STORY ----------------

    def delete_story(story):

        answer = messagebox.askyesno(
            "Delete Story?",
            "Are you sure you want to delete this story? ♡"
        )

        if not answer:
            return

        try:
            with open(
                CSV_FILE,
                "r",
                newline="",
                encoding="utf-8"
            ) as file:
                rows = list(csv.DictReader(file))

            remaining = [
                row for row in rows
                if row["Story ID"] != story["Story ID"]
            ]

            with open(
                CSV_FILE,
                "w",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.DictWriter(
                    file,
                    fieldnames=[
                        "Story ID",
                        "Title",
                        "Description",
                        "Genre",
                        "Chapter",
                        "Filename"
                    ]
                )

                writer.writeheader()
                writer.writerows(remaining)

            filepath = os.path.join(
                STORIES_DIR,
                story["Filename"]
            )

            if os.path.isfile(filepath):
                os.remove(filepath)

            messagebox.showinfo(
                "Deleted ♡",
                "Your story has been deleted!"
            )

            load_stories()

        except (OSError, KeyError) as error:
            messagebox.showerror(
                "Delete Error",
                str(error)
            )

    # ---------------- STORY CARDS ----------------

    def load_stories(search_text=""):

        for widget in story_frame.winfo_children():
            widget.destroy()

        stories = []

        if os.path.exists(CSV_FILE):

            try:
                with open(
                    CSV_FILE,
                    "r",
                    newline="",
                    encoding="utf-8"
                ) as file:

                    reader = csv.DictReader(file)
                    stories = list(reader)

            except (OSError, csv.Error) as error:
                messagebox.showerror(
                    "Library Error",
                    str(error)
                )
                return

        search = search_text.strip().lower()

        if search:
            stories = [
                story for story in stories
                if search in story.get("Title", "").lower()
                or search in story.get("Genre", "").lower()
            ]

        count_label.config(
            text=f"Your Stories ♡  ({len(stories)})"
        )

        if not stories:

            tk.Label(
                story_frame,
                text="🌷 Your bookshelf is waiting!",
                font=("Georgia", 18, "bold"),
                bg=CREAM,
                fg=TEXT
            ).pack(pady=(60, 10))

            tk.Label(
                story_frame,
                text="Save your first story to see it here. ♡",
                font=("Arial", 11),
                bg=CREAM,
                fg=LIGHT_TEXT
            ).pack()

            return

        for story in stories:

            card = tk.Frame(
                story_frame,
                bg=WHITE,
                padx=18,
                pady=15
            )

            card.pack(
                fill="x",
                pady=8
            )

            tk.Label(
                card,
                text="📖  " + story["Title"],
                font=("Georgia", 16, "bold"),
                bg=WHITE,
                fg=DARK_PINK
            ).pack(anchor="w")

            tk.Label(
                card,
                text="Chapter: " + story["Chapter"],
                font=("Arial", 10, "bold"),
                bg=WHITE,
                fg=TEXT
            ).pack(anchor="w", pady=4)

            tk.Label(
                card,
                text="Genre: " + story["Genre"],
                font=("Arial", 10),
                bg=WHITE,
                fg=LIGHT_TEXT
            ).pack(anchor="w")

            tk.Label(
                card,
                text=story["Description"],
                font=("Arial", 10),
                bg=WHITE,
                fg=TEXT,
                wraplength=650,
                justify="left"
            ).pack(anchor="w", pady=5)

            actions = tk.Frame(card, bg=WHITE)
            actions.pack(anchor="e", pady=8)

            tk.Button(
                actions,
                text="📖 Read",
                bg=LAVENDER,
                fg=TEXT,
                relief="flat",
                padx=15,
                pady=7,
                cursor="hand2",
                command=lambda s=story: read_story(s)
            ).pack(side="left", padx=5)

            tk.Button(
                actions,
                text="🗑 Delete",
                bg=PINK,
                fg=DARK_PINK,
                relief="flat",
                padx=15,
                pady=7,
                cursor="hand2",
                command=lambda s=story: delete_story(s)
            ).pack(side="left", padx=5)

    # ---------------- SEARCH FUNCTION ----------------

    def search_stories(event=None):

        search = search_entry.get()

        if search == "Search your stories...":
            search = ""

        load_stories(search)

    search_entry.bind(
        "<KeyRelease>",
        search_stories
    )

    def search_button():
        search_stories()

    tk.Button(
        search_frame,
        text="🔍 Search",
        font=("Arial", 10, "bold"),
        bg=DARK_PINK,
        fg=WHITE,
        relief="flat",
        padx=18,
        pady=8,
        command=search_button
    ).pack(side="right", padx=8)

    # ---------------- LOAD STORIES ----------------

    load_stories()
