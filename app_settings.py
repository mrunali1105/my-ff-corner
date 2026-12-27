
import tkinter as tk
from tkinter import messagebox

from theme_manager import THEMES, load_settings, save_settings


def show_settings(parent, go_home):

    # Clear previous page
    for widget in parent.winfo_children():
        widget.destroy()

    settings = load_settings()

    writer_name = tk.StringVar(value=settings["Writer Name"])
    selected_theme = tk.StringVar(value=settings["Theme"])
    font_size = tk.StringVar(value=settings["Font Size"])

    colors = THEMES[selected_theme.get()]

    # ---------------- MAIN FRAME ----------------

    main_frame = tk.Frame(
        parent,
        bg=colors["bg"]
    )
    main_frame.pack(fill="both", expand=True)

    # ---------------- HEADER ----------------

    header = tk.Frame(
        main_frame,
        bg=colors["accent"],
        height=65
    )
    header.pack(fill="x")
    header.pack_propagate(False)

    tk.Label(
        header,
        text="🎀 My FF Corner ♡",
        font=("Georgia", 20, "bold"),
        bg=colors["accent"],
        fg=colors["primary"]
    ).pack(side="left", padx=25)

    tk.Button(
        header,
        text="← Home",
        command=go_home,
        font=("Arial", 10),
        bg=colors["card"],
        fg=colors["text"],
        activebackground=colors["accent"],
        relief="flat",
        cursor="hand2"
    ).pack(side="right", padx=25, pady=15)

    # ---------------- SCROLLABLE AREA ----------------

    body = tk.Frame(
        main_frame,
        bg=colors["bg"]
    )
    body.pack(fill="both", expand=True)

    canvas = tk.Canvas(
        body,
        bg=colors["bg"],
        highlightthickness=0
    )
    canvas.pack(side="left", fill="both", expand=True)

    scrollbar = tk.Scrollbar(
        body,
        orient="vertical",
        command=canvas.yview
    )
    scrollbar.pack(side="right", fill="y")

    canvas.configure(yscrollcommand=scrollbar.set)

    content = tk.Frame(
        canvas,
        bg=colors["bg"]
    )

    window_id = canvas.create_window(
        (0, 0),
        window=content,
        anchor="nw"
    )

    def update_scroll(event=None):
        canvas.configure(
            scrollregion=canvas.bbox("all")
        )

    def resize_content(event):
        canvas.itemconfigure(
            window_id,
            width=event.width
        )

    content.bind("<Configure>", update_scroll)
    canvas.bind("<Configure>", resize_content)

    # ---------------- SAVE FUNCTION ----------------

    def save_current_settings():

        new_settings = {
            "Writer Name": writer_name.get().strip(),
            "Theme": selected_theme.get(),
            "Font Size": font_size.get()
        }

        save_settings(new_settings)

    # ---------------- THEME SELECTION ----------------

    def select_theme():

        save_current_settings()

        # Reload page with the selected theme
        show_settings(parent, go_home)

    # ---------------- PAGE TITLE ----------------

    tk.Label(
        content,
        text="⚙ Settings",
        font=("Georgia", 25, "bold"),
        bg=colors["bg"],
        fg=colors["text"]
    ).pack(
        anchor="w",
        padx=35,
        pady=(25, 5)
    )

    tk.Label(
        content,
        text="Make your little writing world comfortable. ♡",
        font=("Arial", 10),
        bg=colors["bg"],
        fg=colors["muted"]
    ).pack(
        anchor="w",
        padx=35,
        pady=(0, 20)
    )

    # ---------------- SECTION FUNCTION ----------------

    def create_section(title, symbol):

        section = tk.Frame(
            content,
            bg=colors["card"],
            padx=25,
            pady=20
        )

        section.pack(
            fill="x",
            padx=35,
            pady=10
        )

        tk.Label(
            section,
            text=f"{symbol}  {title}",
            font=("Georgia", 17, "bold"),
            bg=colors["card"],
            fg=colors["primary"]
        ).pack(anchor="w", pady=(0, 15))

        return section

    # ---------------- WRITER PROFILE ----------------

    profile = create_section(
        "Writer Profile",
        "♙"
    )

    tk.Label(
        profile,
        text="Your writer name",
        font=("Arial", 10, "bold"),
        bg=colors["card"],
        fg=colors["text"]
    ).pack(anchor="w")

    tk.Entry(
        profile,
        textvariable=writer_name,
        font=("Arial", 11),
        bg=colors["input"],
        fg=colors["text"],
        insertbackground=colors["text"],
        relief="flat"
    ).pack(
        fill="x",
        pady=10,
        ipady=8
    )

    # ---------------- APPEARANCE ----------------

    appearance = create_section(
        "Appearance",
        "◉"
    )

    tk.Label(
        appearance,
        text="Choose your theme",
        font=("Arial", 10, "bold"),
        bg=colors["card"],
        fg=colors["text"]
    ).pack(
        anchor="w",
        pady=(0, 8)
    )

    theme_names = [
        "Pastel Pink",
        "Lavender Dream",
        "Cream Cozy",
        "Dark Academia"
    ]

    for theme in theme_names:

        tk.Radiobutton(
            appearance,
            text=theme,
            variable=selected_theme,
            value=theme,
            command=select_theme,
            font=("Arial", 10),
            bg=colors["card"],
            fg=colors["text"],
            activebackground=colors["card"],
            activeforeground=colors["primary"],
            selectcolor=colors["input"],
            cursor="hand2"
        ).pack(
            anchor="w",
            pady=6
        )

    # ---------------- READING PREFERENCES ----------------

    reading = create_section(
        "Reading Preferences",
        "▣"
    )

    tk.Label(
        reading,
        text="Default reading font size",
        font=("Arial", 10, "bold"),
        bg=colors["card"],
        fg=colors["text"]
    ).pack(anchor="w")

    tk.Spinbox(
        reading,
        from_=8,
        to=30,
        textvariable=font_size,
        font=("Arial", 11),
        bg=colors["input"],
        fg=colors["text"],
        buttonbackground=colors["accent"],
        insertbackground=colors["text"],
        relief="flat",
        width=10
    ).pack(
        anchor="w",
        pady=10,
        ipady=5
    )

    # ---------------- ABOUT ----------------

    about = create_section(
        "About My FF Corner",
        "♡"
    )

    tk.Label(
        about,
        text=(
            "My FF Corner is your little space to write, "
            "read and save your favourite stories.\n\n"
            "Made with love for story lovers. ♡"
        ),
        font=("Arial", 10),
        bg=colors["card"],
        fg=colors["text"],
        justify="left",
        wraplength=750
    ).pack(anchor="w")

    # ---------------- SAVE BUTTON ----------------

    def save_all_settings():

        try:
            size = int(font_size.get())

            if size < 8 or size > 30:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Invalid Font Size",
                "Please enter a font size between 8 and 30."
            )
            return

        new_settings = {
            "Writer Name": writer_name.get().strip(),
            "Theme": selected_theme.get(),
            "Font Size": str(size)
        }

        save_settings(new_settings)

        messagebox.showinfo(
            "Settings Saved",
            "Your settings have been saved successfully! ♡"
        )

    tk.Button(
        content,
        text="♡  Save Settings",
        command=save_all_settings,
        font=("Arial", 12, "bold"),
        bg=colors["primary"],
        fg=colors["button_text"],
        activebackground=colors["accent"],
        activeforeground=colors["text"],
        relief="flat",
        cursor="hand2",
        padx=25,
        pady=12
    ).pack(pady=25)
