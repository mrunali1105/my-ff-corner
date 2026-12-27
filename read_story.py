
import tkinter as tk
from tkinter import messagebox
import os

from story_manager import get_books, get_chapters, get_chapter_text, COVERS_DIR

try:
    from PIL import Image, ImageTk
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False


# ==========================================
# COLORS
# ==========================================

BG = "#211D1E"
SIDEBAR = "#292324"
CARD = "#30292A"
TEXT = "#F3E9D5"
MUTED = "#B9AAA0"
PRIMARY = "#A33D55"
ACCENT = "#C18A54"


# Keep image references alive
cover_images = []


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def clear_page(parent):
    for widget in parent.winfo_children():
        widget.destroy()


def get_value(data, key, default=""):
    return data.get(key, default) if isinstance(data, dict) else default


def is_published(chapter):
    status = str(get_value(chapter, "Status", "Published")).strip().lower()
    return status == "published"


def load_cover(cover_name, size=(120, 160)):

    if not cover_name or not PIL_AVAILABLE:
        return None

    try:
        filename = os.path.basename(str(cover_name))
        cover_path = os.path.join(COVERS_DIR, filename)

        if not os.path.exists(cover_path):
            return None

        image = Image.open(cover_path)
        image.thumbnail(size)

        return ImageTk.PhotoImage(image)

    except Exception:
        return None


def show_cover(parent, cover_name, size=(120, 160)):

    photo = load_cover(cover_name, size)

    if photo:
        cover_label = tk.Label(
            parent,
            image=photo,
            bg=CARD
        )

        cover_label.image = photo
        cover_label.pack(side="left", padx=(0, 20))

        cover_images.append(photo)

    else:
        placeholder = tk.Label(
            parent,
            text="📖",
            bg=SIDEBAR,
            fg=ACCENT,
            font=("Georgia", 35),
            width=5,
            height=5
        )

        placeholder.pack(side="left", padx=(0, 20))


# ==========================================
# READ STORIES PAGE
# ==========================================

def show_read_stories(parent, go_home):

    global cover_images
    cover_images = []

    clear_page(parent)

    main = tk.Frame(parent, bg=BG)
    main.pack(fill="both", expand=True)

    header = tk.Frame(main, bg=BG)
    header.pack(fill="x", padx=30, pady=20)

    tk.Label(
        header,
        text="Read Stories ♡",
        bg=BG,
        fg=TEXT,
        font=("Georgia", 25, "bold")
    ).pack(anchor="w")

    tk.Label(
        header,
        text="Explore stories and enjoy every chapter.",
        bg=BG,
        fg=MUTED,
        font=("Georgia", 11)
    ).pack(anchor="w", pady=5)

    tk.Button(
        header,
        text="← Home",
        command=go_home,
        bg=PRIMARY,
        fg="white",
        relief="flat",
        padx=18,
        pady=7,
        cursor="hand2"
    ).pack(anchor="w", pady=10)

    # Scrollable story list

    canvas = tk.Canvas(
        main,
        bg=BG,
        highlightthickness=0
    )

    scrollbar = tk.Scrollbar(
        main,
        orient="vertical",
        command=canvas.yview
    )

    list_frame = tk.Frame(canvas, bg=BG)

    window_id = canvas.create_window(
        (0, 0),
        window=list_frame,
        anchor="nw"
    )

    list_frame.bind(
        "<Configure>",
        lambda event: canvas.configure(
            scrollregion=canvas.bbox("all")
        )
    )

    canvas.bind(
        "<Configure>",
        lambda event: canvas.itemconfigure(
            window_id,
            width=event.width
        )
    )

    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True, padx=(30, 0), pady=10)
    scrollbar.pack(side="right", fill="y", padx=(0, 20), pady=10)

    try:
        books = get_books()
    except Exception as error:
        messagebox.showerror(
            "Error",
            f"Could not load stories:\n{error}"
        )
        return

    if not books:
        tk.Label(
            list_frame,
            text="No stories available yet.",
            bg=BG,
            fg=MUTED,
            font=("Georgia", 14)
        ).pack(pady=50)
        return

    found_story = False

    for book in books:

        story_id = get_value(book, "Story ID")

        if not story_id:
            continue

        try:
            chapters = get_chapters(story_id)
        except Exception:
            continue

        published_chapters = [
            chapter for chapter in chapters
            if is_published(chapter)
        ]

        if not published_chapters:
            continue

        found_story = True

        story_card = tk.Frame(
            list_frame,
            bg=CARD,
            padx=20,
            pady=18
        )

        story_card.pack(
            fill="x",
            pady=10,
            padx=5
        )

        # Cover image

        show_cover(
            story_card,
            get_value(book, "Cover")
        )

        # Story information

        info = tk.Frame(story_card, bg=CARD)
        info.pack(side="left", fill="both", expand=True)

        tk.Label(
            info,
            text=get_value(book, "Title", "Untitled Story"),
            bg=CARD,
            fg=ACCENT,
            font=("Georgia", 17, "bold")
        ).pack(anchor="w")

        tk.Label(
            info,
            text=get_value(book, "Description"),
            bg=CARD,
            fg=MUTED,
            font=("Georgia", 10),
            wraplength=600,
            justify="left"
        ).pack(anchor="w", pady=7)

        tk.Label(
            info,
            text=(
                f"Genre: {get_value(book, 'Genre', 'Other')}   "
                f"|   Chapters: {len(published_chapters)}"
            ),
            bg=CARD,
            fg=TEXT,
            font=("Georgia", 9)
        ).pack(anchor="w", pady=5)

        tk.Button(
            info,
            text="Read Story →",
            command=lambda b=published_chapters[0]: show_chapter(
                parent,
                lambda: show_read_stories(parent, go_home),
                b
            ),
            bg=PRIMARY,
            fg="white",
            relief="flat",
            padx=18,
            pady=7,
            cursor="hand2"
        ).pack(anchor="e", pady=5)

    if not found_story:
        tk.Label(
            list_frame,
            text="No published stories yet.\nPublish a chapter to see it here.",
            bg=BG,
            fg=MUTED,
            font=("Georgia", 13),
            justify="center"
        ).pack(pady=50)


# ==========================================
# CHAPTER READER
# ==========================================

def show_chapter(parent, go_back, chapter):

    global cover_images
    cover_images = []

    clear_page(parent)

    story_id = get_value(chapter, "Story ID")

    try:
        chapters = get_chapters(story_id)

        chapters = [
            item for item in chapters
            if is_published(item)
        ]

        if not chapters:
            chapters = [chapter]

    except Exception:
        chapters = [chapter]

    chapters.sort(
        key=lambda item: int(
            get_value(item, "Chapter Number", 1) or 1
        )
    )

    current_id = get_value(chapter, "Chapter ID")
    current_index = 0

    for index, item in enumerate(chapters):
        if get_value(item, "Chapter ID") == current_id:
            current_index = index
            break

    def display_chapter(index):

        global cover_images
        cover_images = []

        clear_page(parent)

        selected = chapters[index]

        title = get_value(selected, "Title", "Untitled Story")

        chapter_title = get_value(
            selected,
            "Chapter",
            f"Chapter {index + 1}"
        )

        try:
            content = get_chapter_text(selected)
        except Exception as error:
            content = ""
            messagebox.showerror(
                "Error",
                f"Could not open chapter:\n{error}"
            )

        header = tk.Frame(parent, bg=BG)
        header.pack(fill="x", padx=35, pady=20)

        tk.Button(
            header,
            text="← Back",
            command=go_back,
            bg=PRIMARY,
            fg="white",
            relief="flat",
            padx=15,
            pady=7,
            cursor="hand2"
        ).pack(anchor="w")

        # Cover and title

        title_frame = tk.Frame(header, bg=BG)
        title_frame.pack(fill="x", pady=15)

        show_cover(
            title_frame,
            get_value(selected, "Cover"),
            size=(100, 140)
        )

        title_info = tk.Frame(title_frame, bg=BG)
        title_info.pack(side="left", fill="both", expand=True)

        tk.Label(
            title_info,
            text=title,
            bg=BG,
            fg=ACCENT,
            font=("Georgia", 22, "bold"),
            wraplength=650,
            justify="left"
        ).pack(anchor="w", pady=10)

        tk.Label(
            title_info,
            text=chapter_title,
            bg=BG,
            fg=TEXT,
            font=("Georgia", 14)
        ).pack(anchor="w")

        # Story content

        content_frame = tk.Frame(
            parent,
            bg=CARD,
            padx=20,
            pady=15
        )

        content_frame.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=10
        )

        text_scroll = tk.Scrollbar(content_frame)
        text_scroll.pack(side="right", fill="y")

        text_area = tk.Text(
            content_frame,
            bg=CARD,
            fg=TEXT,
            font=("Georgia", 12),
            wrap="word",
            relief="flat",
            padx=15,
            pady=15,
            spacing1=4,
            spacing3=8,
            yscrollcommand=text_scroll.set
        )

        text_area.pack(fill="both", expand=True)

        text_scroll.config(command=text_area.yview)

        text_area.insert("1.0", content)
        text_area.config(state="disabled")

        # Chapter navigation

        navigation = tk.Frame(parent, bg=BG)
        navigation.pack(fill="x", padx=35, pady=15)

        if index > 0:
            tk.Button(
                navigation,
                text="← Previous Chapter",
                command=lambda: display_chapter(index - 1),
                bg=SIDEBAR,
                fg=TEXT,
                relief="flat",
                padx=15,
                pady=8,
                cursor="hand2"
            ).pack(side="left")

        if index < len(chapters) - 1:
            tk.Button(
                navigation,
                text="Next Chapter →",
                command=lambda: display_chapter(index + 1),
                bg=PRIMARY,
                fg="white",
                relief="flat",
                padx=15,
                pady=8,
                cursor="hand2"
            ).pack(side="right")

        tk.Label(
            navigation,
            text=f"Chapter {index + 1} of {len(chapters)}",
            bg=BG,
            fg=MUTED,
            font=("Georgia", 10)
        ).pack(side="bottom", pady=5)

    display_chapter(current_index)
