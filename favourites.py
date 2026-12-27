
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
FAV_FILE = os.path.join(BASE_DIR, "favourites.csv")
STORIES_DIR = os.path.join(BASE_DIR, "stories")


# ---------------- FAVOURITES PAGE ----------------

def show_favourites(parent, go_home):

    # Clear previous page
    for widget in parent.winfo_children():
        widget.destroy()

    parent.configure(bg=CREAM)

    all_stories = []
    favourite_stories = []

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
        text="💗 My Favourite Stories",
        font=("Georgia", 24, "bold"),
        bg=CREAM,
        fg=TEXT
    ).pack(anchor="w", padx=30, pady=(20, 5))

    tk.Label(
        parent,
        text="A special little corner for the stories you love. ♡",
        font=("Arial", 10),
        bg=CREAM,
        fg=LIGHT_TEXT
    ).pack(anchor="w", padx=30)

    # ---------------- MAIN AREA ----------------

    main_area = tk.Frame(parent, bg=CREAM)
    main_area.pack(
        fill="both",
        expand=True,
        padx=25,
        pady=20
    )

    # ---------------- LEFT SIDE ----------------

    left = tk.Frame(
        main_area,
        bg=LAVENDER,
        width=280,
        padx=15,
        pady=15
    )

    left.pack(
        side="left",
        fill="y",
        padx=(0, 15)
    )

    left.pack_propagate(False)

    tk.Label(
        left,
        text="🌷 Add a Favourite",
        font=("Georgia", 15, "bold"),
        bg=LAVENDER,
        fg=TEXT
    ).pack(pady=10)

    tk.Label(
        left,
        text="Choose a saved story:",
        font=("Arial", 10),
        bg=LAVENDER,
        fg=TEXT
    ).pack(anchor="w", pady=(15, 5))

    story_var = tk.StringVar()

    story_dropdown = tk.OptionMenu(
        left,
        story_var,
        "No stories available"
    )

    story_dropdown.config(
        font=("Arial", 10),
        bg=WHITE,
        fg=TEXT,
        relief="flat",
        highlightthickness=0
    )

    story_dropdown.pack(fill="x", pady=5)

    tk.Button(
        left,
        text="💗 Add to Favourites",
        font=("Arial", 10, "bold"),
        bg=DARK_PINK,
        fg=WHITE,
        activebackground="#C86D9E",
        relief="flat",
        cursor="hand2",
        pady=10,
        command=lambda: add_favourite()
    ).pack(fill="x", pady=15)

    tk.Label(
        left,
        text="♡ ♡ ♡",
        font=("Georgia", 22),
        bg=LAVENDER,
        fg=DARK_PINK
    ).pack(pady=20)

    tk.Label(
        left,
        text="Keep your favourite stories\nclose to your heart.",
        font=("Georgia", 11, "italic"),
        bg=LAVENDER,
        fg=TEXT,
        justify="center"
    ).pack()

    # ---------------- RIGHT SIDE ----------------

    right = tk.Frame(
        main_area,
        bg=CREAM
    )

    right.pack(
        side="left",
        fill="both",
        expand=True
    )

    # ---------------- SEARCH ----------------

    search_frame = tk.Frame(right, bg=CREAM)
    search_frame.pack(fill="x", pady=(0, 15))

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

    tk.Label(
        right,
        text="♡ Your Loved Stories ♡",
        font=("Georgia", 17, "bold"),
        bg=CREAM,
        fg=TEXT
    ).pack(anchor="w", pady=5)

    count_label = tk.Label(
        right,
        text="0 Favourites",
        font=("Arial", 10),
        bg=CREAM,
        fg=LIGHT_TEXT
    )

    count_label.pack(anchor="w", pady=5)

    # ---------------- SCROLLABLE AREA ----------------

    container = tk.Frame(right, bg=CREAM)
    container.pack(fill="both", expand=True)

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

    cards_frame = tk.Frame(canvas, bg=CREAM)

    window_id = canvas.create_window(
        (0, 0),
        window=cards_frame,
        anchor="nw"
    )

    canvas.configure(
        yscrollcommand=scrollbar.set
    )

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    cards_frame.bind(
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

    # ---------------- LOAD CSV DATA ----------------

    def load_data():

        all_stories.clear()
        favourite_stories.clear()

        # Load all stories

        if os.path.exists(CSV_FILE):

            try:
                with open(
                    CSV_FILE,
                    "r",
                    newline="",
                    encoding="utf-8"
                ) as file:

                    reader = csv.DictReader(file)
                    all_stories.extend(reader)

            except (OSError, csv.Error) as error:
                messagebox.showerror(
                    "Error",
                    str(error)
                )

        # Load favourite IDs

        favourite_ids = set()

        if os.path.exists(FAV_FILE):

            try:
                with open(
                    FAV_FILE,
                    "r",
                    newline="",
                    encoding="utf-8"
                ) as file:

                    reader = csv.DictReader(file)

                    for row in reader:
                        favourite_ids.add(row["Story ID"])

            except (OSError, csv.Error, KeyError) as error:
                messagebox.showerror(
                    "Error",
                    str(error)
                )

        # Match favourite IDs with stories

        for story in all_stories:

            if story.get("Story ID") in favourite_ids:
                favourite_stories.append(story)

        # Update dropdown

        menu = story_dropdown["menu"]
        menu.delete(0, "end")

        if all_stories:

            for story in all_stories:

                title = story.get("Title", "Untitled")

                menu.add_command(
                    label=title,
                    command=lambda s=story: story_var.set(
                        s.get("Story ID", "")
                    )
                )

            if not story_var.get():
                story_var.set(
                    all_stories[0].get("Story ID", "")
                )

        else:
            story_var.set("No stories available")

            menu.add_command(
                label="No stories available",
                command=lambda: story_var.set(
                    "No stories available"
                )
            )

    # ---------------- SAVE FAVOURITES CSV ----------------

    def save_favourites():

        try:
            with open(
                FAV_FILE,
                "w",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.writer(file)

                writer.writerow(["Story ID"])

                for story in favourite_stories:
                    writer.writerow([
                        story.get("Story ID", "")
                    ])

            return True

        except OSError as error:

            messagebox.showerror(
                "Save Error",
                str(error)
            )

            return False

    # ---------------- ADD FAVOURITE ----------------

    def add_favourite():

        selected_id = story_var.get()

        if not selected_id or selected_id == "No stories available":

            messagebox.showwarning(
                "No Story",
                "Please select a story first!"
            )
            return

        already_added = any(
            story.get("Story ID") == selected_id
            for story in favourite_stories
        )

        if already_added:

            messagebox.showinfo(
                "Already Added ♡",
                "This story is already in your favourites!"
            )
            return

        for story in all_stories:

            if story.get("Story ID") == selected_id:

                favourite_stories.append(story)

                if save_favourites():

                    messagebox.showinfo(
                        "Added! 💗",
                        "Your story is now a favourite!"
                    )

                    display_favourites(search_entry.get())

                else:
                    favourite_stories.remove(story)

                return

    # ---------------- READ FAVOURITE ----------------

    def read_story(story):

        filepath = os.path.join(
            STORIES_DIR,
            story.get("Filename", "")
        )

        if not os.path.isfile(filepath):

            messagebox.showerror(
                "Story Missing",
                "The story file could not be found!"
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
                "Reading Error",
                str(error)
            )
            return

        reader_window = tk.Toplevel(parent)

        reader_window.title(
            story.get("Title", "My Story")
        )

        reader_window.geometry("750x600")
        reader_window.configure(bg=CREAM)

        tk.Label(
            reader_window,
            text="📖 " + story.get("Title", ""),
            font=("Georgia", 21, "bold"),
            bg=PINK,
            fg=DARK_PINK
        ).pack(fill="x", pady=15)

        tk.Label(
            reader_window,
            text=story.get("Chapter", ""),
            font=("Georgia", 13, "italic"),
            bg=CREAM,
            fg=TEXT
        ).pack(pady=10)

        text_frame = tk.Frame(
            reader_window,
            bg=CREAM
        )

        text_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        scroll = tk.Scrollbar(text_frame)
        scroll.pack(side="right", fill="y")

        text_box = tk.Text(
            text_frame,
            font=("Georgia", 12),
            bg=WHITE,
            fg=TEXT,
            wrap="word",
            padx=20,
            pady=20,
            relief="flat",
            yscrollcommand=scroll.set
        )

        text_box.pack(fill="both", expand=True)

        scroll.config(command=text_box.yview)

        text_box.insert("1.0", content)
        text_box.config(state="disabled")

        tk.Button(
            reader_window,
            text="Close ♡",
            bg=DARK_PINK,
            fg=WHITE,
            relief="flat",
            padx=25,
            pady=10,
            command=reader_window.destroy
        ).pack(pady=10)

    # ---------------- REMOVE FAVOURITE ----------------

    def remove_favourite(story):

        answer = messagebox.askyesno(
            "Remove Favourite?",
            "Remove this story from your favourites? ♡"
        )

        if not answer:
            return

        original = favourite_stories.copy()

        favourite_stories[:] = [
            item for item in favourite_stories
            if item.get("Story ID") != story.get("Story ID")
        ]

        if save_favourites():

            messagebox.showinfo(
                "Removed ♡",
                "Story removed from favourites!"
            )

            display_favourites(search_entry.get())

        else:
            favourite_stories[:] = original

    # ---------------- DISPLAY FAVOURITES ----------------

    def display_favourites(search_text=""):

        for widget in cards_frame.winfo_children():
            widget.destroy()

        search = search_text.strip().lower()

        filtered = [
            story for story in favourite_stories
            if search in story.get("Title", "").lower()
            or search in story.get("Genre", "").lower()
        ]

        count_label.config(
            text=f"{len(filtered)} Favourites ♡"
        )

        if not filtered:

            tk.Label(
                cards_frame,
                text="💗 No favourites found!",
                font=("Georgia", 18, "bold"),
                bg=CREAM,
                fg=TEXT
            ).pack(pady=(70, 10))

            tk.Label(
                cards_frame,
                text="Add your favourite stories to see them here. ♡",
                font=("Arial", 10),
                bg=CREAM,
                fg=LIGHT_TEXT
            ).pack()

            return

        for story in filtered:

            card = tk.Frame(
                cards_frame,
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
                text="💗 " + story.get("Title", "Untitled"),
                font=("Georgia", 16, "bold"),
                bg=WHITE,
                fg=DARK_PINK
            ).pack(anchor="w")

            tk.Label(
                card,
                text="Chapter: " + story.get("Chapter", ""),
                font=("Arial", 10),
                bg=WHITE,
                fg=TEXT
            ).pack(anchor="w", pady=4)

            tk.Label(
                card,
                text="Genre: " + story.get("Genre", ""),
                font=("Arial", 10),
                bg=WHITE,
                fg=LIGHT_TEXT
            ).pack(anchor="w")

            tk.Label(
                card,
                text=story.get("Description", ""),
                font=("Arial", 10),
                bg=WHITE,
                fg=TEXT,
                wraplength=500,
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
                text="💔 Remove",
                bg=PINK,
                fg=DARK_PINK,
                relief="flat",
                padx=15,
                pady=7,
                cursor="hand2",
                command=lambda s=story: remove_favourite(s)
            ).pack(side="left", padx=5)

    # ---------------- SEARCH ----------------

    def search_favourites(event=None):

        display_favourites(search_entry.get())

    search_entry.bind(
        "<KeyRelease>",
        search_favourites
    )

    # ---------------- INITIAL LOAD ----------------

    load_data()
    display_favourites()
