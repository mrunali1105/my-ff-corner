
import tkinter as tk
from tkinter import messagebox

from story_manager import load_rows, get_chapter_text, delete_chapter
from write_story import show_write_story

BG = "#211D1E"
SIDEBAR = "#292324"
CARD = "#30292A"
TEXT = "#F3E9D5"
MUTED = "#B9AAA0"
PRIMARY = "#A33D55"
ACCENT = "#C18A54"
WHITE = "#FFFFFF"


def show_drafts(parent, go_home):

    for widget in parent.winfo_children():
        widget.destroy()

    tk.Label(
        parent, text="Draft Archive",
        bg=BG, fg=TEXT, font=("Georgia", 25, "bold")
    ).pack(anchor="w", padx=30, pady=(25, 5))

    tk.Label(
        parent,
        text="Your unfinished chapters are waiting here.",
        bg=BG, fg=MUTED, font=("Georgia", 11)
    ).pack(anchor="w", padx=32, pady=(0, 15))

    search_var = tk.StringVar()

    tk.Entry(
        parent, textvariable=search_var,
        bg=SIDEBAR, fg=TEXT, insertbackground=TEXT,
        relief="flat", font=("Georgia", 11)
    ).pack(fill="x", padx=30, ipady=9)

    container = tk.Frame(parent, bg=BG)
    container.pack(fill="both", expand=True, padx=25, pady=15)

    canvas = tk.Canvas(container, bg=BG, highlightthickness=0)
    scrollbar = tk.Scrollbar(container, command=canvas.yview)
    cards = tk.Frame(canvas, bg=BG)

    cards.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    window = canvas.create_window((0, 0), window=cards, anchor="nw")

    canvas.bind(
        "<Configure>",
        lambda e: canvas.itemconfig(window, width=e.width)
    )

    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    count_label = tk.Label(
        parent, text="0 draft chapters",
        bg=BG, fg=ACCENT, font=("Georgia", 10)
    )
    count_label.pack(anchor="e", padx=35)

    def preview(chapter):

        window = tk.Toplevel(parent)
        window.title("Chapter Preview")
        window.geometry("750x600")
        window.configure(bg=BG)

        tk.Label(
            window, text=chapter.get("Title", "Untitled"),
            bg=BG, fg=TEXT, font=("Georgia", 20, "bold")
        ).pack(pady=(20, 5))

        tk.Label(
            window,
            text=chapter.get("Chapter", "Untitled Chapter"),
            bg=BG, fg=ACCENT, font=("Georgia", 13)
        ).pack(pady=5)

        text = tk.Text(
            window, bg=CARD, fg=TEXT,
            font=("Georgia", 12), wrap="word",
            padx=20, pady=20, relief="flat"
        )
        text.pack(fill="both", expand=True, padx=20, pady=15)

        text.insert("1.0", get_chapter_text(chapter))
        text.config(state="disabled")

    def refresh():

        for widget in cards.winfo_children():
            widget.destroy()

        query = search_var.get().strip().lower()

        drafts = [
            row for row in load_rows()
            if row.get("Status", "").lower() == "draft"
        ]

        if query:
            drafts = [
                row for row in drafts
                if query in row.get("Title", "").lower()
                or query in row.get("Chapter", "").lower()
                or query in row.get("Genre", "").lower()
            ]

        count_label.config(
            text=f"{len(drafts)} draft chapter(s)"
        )

        if not drafts:
            tk.Label(
                cards, text="No drafts found ♡",
                bg=BG, fg=MUTED, font=("Georgia", 15)
            ).pack(pady=60)
            return

        for chapter in drafts:

            card = tk.Frame(cards, bg=CARD, padx=20, pady=15)
            card.pack(fill="x", pady=9)

            tk.Label(
                card, text=chapter.get("Title", "Untitled"),
                bg=CARD, fg=TEXT, font=("Georgia", 17, "bold")
            ).pack(anchor="w")

            tk.Label(
                card,
                text=f'Chapter {chapter.get("Chapter Number", "1")} — {chapter.get("Chapter", "")}',
                bg=CARD, fg=ACCENT, font=("Georgia", 10)
            ).pack(anchor="w", pady=5)

            tk.Label(
                card, text=chapter.get("Description", ""),
                bg=CARD, fg=MUTED, wraplength=750,
                justify="left"
            ).pack(anchor="w", pady=5)

            actions = tk.Frame(card, bg=CARD)
            actions.pack(anchor="w", pady=(10, 0))

            tk.Button(
                actions, text="Preview",
                bg=SIDEBAR, fg=TEXT, relief="flat",
                padx=13, pady=7,
                command=lambda c=chapter: preview(c)
            ).pack(side="left", padx=(0, 7))

            tk.Button(
                actions, text="✎ Continue Editing",
                bg=ACCENT, fg=WHITE, relief="flat",
                padx=13, pady=7,
                command=lambda c=chapter: show_write_story(
                    parent,
                    lambda: show_drafts(parent, go_home),
                    story_to_edit=c
                )
            ).pack(side="left", padx=7)

            tk.Button(
                actions, text="Delete",
                bg=PRIMARY, fg=WHITE, relief="flat",
                padx=13, pady=7,
                command=lambda c=chapter: remove(c)
            ).pack(side="left", padx=7)

    def remove(chapter):

        if messagebox.askyesno(
            "Delete Chapter",
            "Are you sure you want to delete this draft chapter?"
        ):
            delete_chapter(chapter.get("Chapter ID", ""))
            refresh()

    search_var.trace_add("write", lambda *args: refresh())
    refresh()
