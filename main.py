
import tkinter as tk
from tkinter import messagebox

from accounts import register_user, login_user
from theme_manager import load_settings, get_theme

from write_story import show_write_story
from library import show_library
from read_story import show_read_stories
from favourites import show_favourites
from app_settings import show_settings
from drafts import show_drafts


# ==========================================
# APPLICATION
# ==========================================

root = tk.Tk()
root.title("My FF Corner")
root.geometry("1150x720")
root.minsize(950, 600)

current_user = None


# ==========================================
# COLORS
# ==========================================

def colors():

    theme = get_theme()

    return {
        "bg": theme.get("bg", "#211D1E"),
        "sidebar": theme.get("sidebar", "#292324"),
        "card": theme.get("card", "#30292A"),
        "text": theme.get("text", "#F3E9D5"),
        "muted": theme.get("muted", "#B9AAA0"),
        "primary": theme.get("primary", "#A33D55"),
        "accent": theme.get("accent", "#C18A54"),
        "input": theme.get("input", "#393132"),
        "button_text": theme.get("button_text", "#FFFFFF")
    }


# ==========================================
# CLEAR WINDOW
# ==========================================

def clear_page():

    for widget in root.winfo_children():
        widget.destroy()


# ==========================================
# OPEN PAGE
# ==========================================

def open_page(page_function):

    clear_page()

    theme = colors()

    content = tk.Frame(
        root,
        bg=theme["bg"]
    )

    content.pack(
        fill="both",
        expand=True
    )

    page_function(content, show_home)


# ==========================================
# LOGOUT
# ==========================================

def logout():

    global current_user

    answer = messagebox.askyesno(
        "Logout",
        "Are you sure you want to logout?"
    )

    if answer:
        current_user = None
        show_login()


# ==========================================
# DASHBOARD
# ==========================================

def show_home():

    clear_page()

    theme = colors()

    bg = theme["bg"]
    sidebar_color = theme["sidebar"]
    card_color = theme["card"]
    text_color = theme["text"]
    muted_color = theme["muted"]
    primary = theme["primary"]
    accent = theme["accent"]
    button_text = theme["button_text"]

    main = tk.Frame(root, bg=bg)
    main.pack(fill="both", expand=True)

    # SIDEBAR

    sidebar = tk.Frame(
        main,
        bg=sidebar_color,
        width=235
    )

    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)

    tk.Label(
        sidebar,
        text="My FF Corner",
        bg=sidebar_color,
        fg=accent,
        font=("Georgia", 20, "bold")
    ).pack(pady=(30, 5))

    tk.Label(
        sidebar,
        text="Your little writing world ♡",
        bg=sidebar_color,
        fg=muted_color,
        font=("Georgia", 9)
    ).pack(pady=(0, 30))

    navigation = [
        ("⌂  Home", show_home),
        ("✎  Write Story", lambda: open_page(show_write_story)),
        ("▤  My Library", lambda: open_page(show_library)),
        ("▧  Draft Archive", lambda: open_page(show_drafts)),
        ("♡  Read Stories", lambda: open_page(show_read_stories)),
        ("★  Favourites", lambda: open_page(show_favourites)),
        ("⚙  Settings", lambda: open_page(show_settings))
    ]

    for label, command in navigation:

        tk.Button(
            sidebar,
            text=label,
            command=command,
            bg=sidebar_color,
            fg=text_color,
            activebackground=primary,
            activeforeground=button_text,
            relief="flat",
            anchor="w",
            padx=22,
            pady=13,
            font=("Georgia", 10),
            cursor="hand2"
        ).pack(fill="x", padx=8, pady=2)

    tk.Button(
        sidebar,
        text="↪  Logout",
        command=logout,
        bg=primary,
        fg=button_text,
        activebackground=accent,
        relief="flat",
        font=("Georgia", 10),
        cursor="hand2"
    ).pack(side="bottom", fill="x", padx=15, pady=20)

    # DASHBOARD CONTENT

    dashboard = tk.Frame(main, bg=bg)
    dashboard.pack(side="right", fill="both", expand=True)

    header = tk.Frame(dashboard, bg=bg)
    header.pack(fill="x", padx=35, pady=(35, 15))

    settings = load_settings() or {}

    writer_name = settings.get(
        "Writer Name",
        current_user.get("username", "Writer")
        if current_user else "Writer"
    )

    tk.Label(
        header,
        text=f"Welcome back, {writer_name} ♡",
        bg=bg,
        fg=text_color,
        font=("Georgia", 25, "bold")
    ).pack(anchor="w")

    tk.Label(
        header,
        text="Every great story begins with a single word.",
        bg=bg,
        fg=muted_color,
        font=("Georgia", 11)
    ).pack(anchor="w", pady=7)

    # FEATURE CARDS

    cards_frame = tk.Frame(dashboard, bg=bg)

    cards_frame.pack(
        fill="both",
        expand=True,
        padx=35,
        pady=20
    )

    card_details = [
        (
            "✎",
            "Writing Studio",
            "Create a new story or continue writing.",
            show_write_story
        ),
        (
            "▤",
            "My Library",
            "Explore your books and chapters.",
            show_library
        ),
        (
            "▧",
            "Draft Archive",
            "Continue working on unfinished chapters.",
            show_drafts
        ),
        (
            "♡",
            "Favourites",
            "Your favourite stories in one place.",
            show_favourites
        )
    ]

    def create_card(parent, icon, title, description, page):

        card = tk.Frame(
            parent,
            bg=card_color,
            padx=20,
            pady=20,
            cursor="hand2"
        )

        tk.Label(
            card,
            text=icon,
            bg=card_color,
            fg=accent,
            font=("Georgia", 25)
        ).pack(anchor="w")

        tk.Label(
            card,
            text=title,
            bg=card_color,
            fg=text_color,
            font=("Georgia", 15, "bold")
        ).pack(anchor="w", pady=(10, 5))

        tk.Label(
            card,
            text=description,
            bg=card_color,
            fg=muted_color,
            font=("Georgia", 9),
            wraplength=250,
            justify="left"
        ).pack(anchor="w")

        def open_card(event=None):
            open_page(page)

        card.bind("<Button-1>", open_card)

        for child in card.winfo_children():
            child.bind("<Button-1>", open_card)

        return card

    for index, details in enumerate(card_details):

        row = index // 2
        column = index % 2

        card = create_card(
            cards_frame,
            *details
        )

        card.grid(
            row=row,
            column=column,
            sticky="nsew",
            padx=10,
            pady=10
        )

    cards_frame.grid_columnconfigure(0, weight=1)
    cards_frame.grid_columnconfigure(1, weight=1)
    cards_frame.grid_rowconfigure(0, weight=1)
    cards_frame.grid_rowconfigure(1, weight=1)

    tk.Label(
        dashboard,
        text="Made with love for every storyteller ♡",
        bg=bg,
        fg=muted_color,
        font=("Georgia", 9)
    ).pack(side="bottom", pady=15)


# ==========================================
# LOGIN PAGE
# ==========================================

def show_login():

    clear_page()

    theme = colors()

    bg = theme["bg"]
    card = theme["card"]
    text = theme["text"]
    muted = theme["muted"]
    accent = theme["accent"]
    primary = theme["primary"]
    input_color = theme["input"]
    button_text = theme["button_text"]

    container = tk.Frame(root, bg=bg)
    container.pack(fill="both", expand=True)

    login_box = tk.Frame(
        container,
        bg=card,
        padx=45,
        pady=40
    )

    login_box.place(
        relx=0.5,
        rely=0.5,
        anchor="center"
    )

    tk.Label(
        login_box,
        text="My FF Corner",
        bg=card,
        fg=accent,
        font=("Georgia", 28, "bold")
    ).pack(pady=(0, 8))

    tk.Label(
        login_box,
        text="Welcome back, storyteller ♡",
        bg=card,
        fg=muted,
        font=("Georgia", 11)
    ).pack(pady=(0, 25))

    tk.Label(
        login_box,
        text="Username or Email",
        bg=card,
        fg=text
    ).pack(anchor="w")

    username_entry = tk.Entry(
        login_box,
        bg=input_color,
        fg=text,
        insertbackground=text,
        relief="flat",
        width=35,
        font=("Georgia", 11)
    )

    username_entry.pack(pady=(6, 15), ipady=9)

    tk.Label(
        login_box,
        text="Password",
        bg=card,
        fg=text
    ).pack(anchor="w")

    password_entry = tk.Entry(
        login_box,
        bg=input_color,
        fg=text,
        insertbackground=text,
        show="*",
        relief="flat",
        width=35,
        font=("Georgia", 11)
    )

    password_entry.pack(pady=(6, 20), ipady=9)

    def login():

        global current_user

        username = username_entry.get().strip()
        password = password_entry.get()

        if not username or not password:
            messagebox.showwarning(
                "Missing Details",
                "Please enter your username and password."
            )
            return

        success, result = login_user(username, password)

        if success:
            current_user = result
            show_home()
        else:
            messagebox.showerror(
                "Login Failed",
                str(result)
            )

    tk.Button(
        login_box,
        text="Login",
        command=login,
        bg=primary,
        fg=button_text,
        relief="flat",
        width=30,
        pady=10,
        font=("Georgia", 11, "bold"),
        cursor="hand2"
    ).pack(pady=5)

    tk.Button(
        login_box,
        text="Create New Account",
        command=show_register,
        bg=card,
        fg=accent,
        relief="flat",
        font=("Georgia", 10),
        cursor="hand2"
    ).pack(pady=10)

    password_entry.bind(
        "<Return>",
        lambda event: login()
    )

    username_entry.focus_set()


# ==========================================
# REGISTER PAGE
# ==========================================

def show_register():

    clear_page()

    theme = colors()

    bg = theme["bg"]
    card = theme["card"]
    text = theme["text"]
    accent = theme["accent"]
    primary = theme["primary"]
    input_color = theme["input"]
    button_text = theme["button_text"]

    container = tk.Frame(root, bg=bg)
    container.pack(fill="both", expand=True)

    register_box = tk.Frame(
        container,
        bg=card,
        padx=45,
        pady=35
    )

    register_box.place(
        relx=0.5,
        rely=0.5,
        anchor="center"
    )

    tk.Label(
        register_box,
        text="Join My FF Corner ♡",
        bg=card,
        fg=accent,
        font=("Georgia", 25, "bold")
    ).pack(pady=(0, 20))

    def create_field(label, show=None):

        tk.Label(
            register_box,
            text=label,
            bg=card,
            fg=text
        ).pack(anchor="w")

        entry = tk.Entry(
            register_box,
            bg=input_color,
            fg=text,
            insertbackground=text,
            show=show,
            relief="flat",
            width=35,
            font=("Georgia", 11)
        )

        entry.pack(pady=(5, 13), ipady=8)

        return entry

    username_entry = create_field("Username")
    email_entry = create_field("Email")
    password_entry = create_field("Password", "*")
    confirm_entry = create_field("Confirm Password", "*")

    def register():

        username = username_entry.get().strip()
        email = email_entry.get().strip()
        password = password_entry.get()
        confirm = confirm_entry.get()

        if not username or not email or not password or not confirm:
            messagebox.showwarning(
                "Missing Details",
                "Please fill in all the fields."
            )
            return

        if password != confirm:
            messagebox.showerror(
                "Password Error",
                "Passwords do not match."
            )
            return

        success, message = register_user(
            username,
            email,
            password
        )

        if success:
            messagebox.showinfo(
                "Account Created ♡",
                str(message)
            )
            show_login()
        else:
            messagebox.showerror(
                "Registration Failed",
                str(message)
            )

    tk.Button(
        register_box,
        text="Create Account",
        command=register,
        bg=primary,
        fg=button_text,
        relief="flat",
        width=30,
        pady=10,
        font=("Georgia", 11, "bold"),
        cursor="hand2"
    ).pack(pady=8)

    tk.Button(
        register_box,
        text="Already have an account? Login",
        command=show_login,
        bg=card,
        fg=accent,
        relief="flat",
        cursor="hand2"
    ).pack(pady=5)


# ==========================================
# START APPLICATION
# ==========================================

show_login()

root.mainloop()
