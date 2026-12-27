
# import csv
# import os


# # ==========================================
# # FILE LOCATION
# # ==========================================

# BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# SETTINGS_FILE = os.path.join(BASE_DIR, "settings.csv")


# # ==========================================
# # AVAILABLE THEMES
# # ==========================================

# THEMES = {

#     "Pastel Pink": {
#         "bg": "#FFF0F5",
#         "card": "#FFFFFF",
#         "text": "#70566A",
#         "muted": "#A58A9D",
#         "primary": "#D77FAE",
#         "accent": "#F8DCEB",
#         "input": "#FFF9FC",
#         "button_text": "#FFFFFF"
#     },

#     "Lavender Dream": {
#         "bg": "#F3EEFF",
#         "card": "#FFFFFF",
#         "text": "#625477",
#         "muted": "#9A8BB5",
#         "primary": "#9878C9",
#         "accent": "#E4D9FA",
#         "input": "#FAF8FF",
#         "button_text": "#FFFFFF"
#     },

#     "Cream Cozy": {
#         "bg": "#FFF8E9",
#         "card": "#FFFFFF",
#         "text": "#705C45",
#         "muted": "#A28C70",
#         "primary": "#B88A55",
#         "accent": "#F1E2C7",
#         "input": "#FFFCF5",
#         "button_text": "#FFFFFF"
#     },

#     "Dark Academia": {
#         "bg": "#171515",
#         "card": "#252020",
#         "text": "#E8DCC8",
#         "muted": "#B5A48C",
#         "primary": "#9B3547",
#         "accent": "#35282A",
#         "input": "#302929",
#         "button_text": "#FFFFFF"
#     }

# }


# # ==========================================
# # DEFAULT SETTINGS
# # ==========================================

# DEFAULT_SETTINGS = {
#     "Writer Name": "Pookie Writer",
#     "Theme": "Pastel Pink",
#     "Font Size": "12"
# }


# # ==========================================
# # LOAD SETTINGS
# # ==========================================

# def load_settings():

#     settings = DEFAULT_SETTINGS.copy()

#     if not os.path.exists(SETTINGS_FILE):
#         save_settings(settings)
#         return settings

#     try:

#         with open(
#             SETTINGS_FILE,
#             "r",
#             newline="",
#             encoding="utf-8"
#         ) as file:

#             reader = csv.DictReader(file)

#             for row in reader:

#                 key = row.get("Setting")
#                 value = row.get("Value")

#                 if key in settings and value is not None:
#                     settings[key] = value

#     except (OSError, csv.Error):
#         return DEFAULT_SETTINGS.copy()

#     # Check whether the saved theme exists

#     if settings["Theme"] not in THEMES:
#         settings["Theme"] = "Pastel Pink"

#     # Check font size

#     try:
#         font_size = int(settings["Font Size"])

#         if not 8 <= font_size <= 30:
#             settings["Font Size"] = "12"

#     except (ValueError, TypeError):
#         settings["Font Size"] = "12"

#     return settings


# # ==========================================
# # SAVE SETTINGS
# # ==========================================

# def save_settings(settings):

#     current_settings = DEFAULT_SETTINGS.copy()
#     current_settings.update(settings)

#     if current_settings["Theme"] not in THEMES:
#         current_settings["Theme"] = "Pastel Pink"

#     try:
#         font_size = int(current_settings["Font Size"])

#         if not 8 <= font_size <= 30:
#             current_settings["Font Size"] = "12"

#     except (ValueError, TypeError):
#         current_settings["Font Size"] = "12"

#     try:

#         with open(
#             SETTINGS_FILE,
#             "w",
#             newline="",
#             encoding="utf-8"
#         ) as file:

#             writer = csv.writer(file)

#             writer.writerow(["Setting", "Value"])

#             for key, value in current_settings.items():
#                 writer.writerow([key, value])

#         return True

#     except OSError:
#         return False


# # ==========================================
# # GET CURRENT THEME
# # ==========================================

# def get_theme():

#     settings = load_settings()

#     selected_theme = settings["Theme"]

#     return THEMES[selected_theme].copy()


# # ==========================================
# # CHANGE THEME
# # ==========================================

# def change_theme(theme_name):

#     if theme_name not in THEMES:
#         return False

#     settings = load_settings()

#     settings["Theme"] = theme_name

#     return save_settings(settings)


# # ==========================================
# # GET ALL THEME NAMES
# # ==========================================

# def get_theme_names():

#     return list(THEMES.keys())

import csv
import os

# ==========================================
# MY FF CORNER - THEME MANAGER
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SETTINGS_FILE = os.path.join(BASE_DIR, "settings.csv")


# ==========================================
# THEMES
# ==========================================

THEMES = {

    "Dark Academia": {
        "bg": "#211D1E",
        "sidebar": "#292324",
        "card": "#30292A",
        "text": "#F3E9D5",
        "muted": "#B9AAA0",
        "primary": "#A33D55",
        "accent": "#C18A54",
        "input": "#393132",
        "button_text": "#FFFFFF",
        "border": "#493B3C"
    },

    "Pastel Pink": {
        "bg": "#FFF4F8",
        "sidebar": "#F8DCEB",
        "card": "#FFFFFF",
        "text": "#70566A",
        "muted": "#A58A9D",
        "primary": "#D77FAE",
        "accent": "#E9A7C8",
        "input": "#FFFFFF",
        "button_text": "#FFFFFF",
        "border": "#F1C9DD"
    },

    "Lavender Dream": {
        "bg": "#F6F2FF",
        "sidebar": "#E9E1FA",
        "card": "#FFFFFF",
        "text": "#66577F",
        "muted": "#A093B7",
        "primary": "#927BC4",
        "accent": "#B5A3E0",
        "input": "#FFFFFF",
        "button_text": "#FFFFFF",
        "border": "#DCD1F3"
    },

    "Cream Cozy": {
        "bg": "#FFF9F0",
        "sidebar": "#F1E5D3",
        "card": "#FFFFFF",
        "text": "#705B45",
        "muted": "#A8957D",
        "primary": "#A77D4E",
        "accent": "#D1AD7C",
        "input": "#FFFFFF",
        "button_text": "#FFFFFF",
        "border": "#E9DCC8"
    }

}


# ==========================================
# DEFAULT SETTINGS
# ==========================================

DEFAULT_SETTINGS = {
    "Writer Name": "Writer",
    "Theme": "Dark Academia",
    "Font Size": "12"
}


# ==========================================
# LOAD SETTINGS
# ==========================================

def load_settings():

    settings = DEFAULT_SETTINGS.copy()

    if not os.path.exists(SETTINGS_FILE):
        save_settings(settings)
        return settings

    try:

        with open(
            SETTINGS_FILE,
            "r",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)
            rows = list(reader)

            if not rows:
                return settings

            row = rows[0]

            # Support the existing one-row CSV format
            for key in settings:

                if key in row and row[key]:
                    settings[key] = row[key]

            # Also support a Setting, Value format
            if "Setting" in row and "Value" in row:

                for item in rows:

                    name = item.get("Setting", "")
                    value = item.get("Value", "")

                    if name in settings and value:
                        settings[name] = value

    except (OSError, csv.Error):
        return settings

    # Validate theme
    if settings["Theme"] not in THEMES:
        settings["Theme"] = "Dark Academia"

    return settings


# ==========================================
# SAVE SETTINGS
# ==========================================

def save_settings(settings):

    current = DEFAULT_SETTINGS.copy()
    current.update(settings)

    if current["Theme"] not in THEMES:
        current["Theme"] = "Dark Academia"

    try:

        with open(
            SETTINGS_FILE,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            fieldnames = [
                "Writer Name",
                "Theme",
                "Font Size"
            ]

            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )

            writer.writeheader()

            writer.writerow({
                "Writer Name": current["Writer Name"],
                "Theme": current["Theme"],
                "Font Size": current["Font Size"]
            })

        return True

    except OSError:
        return False


# ==========================================
# GET CURRENT THEME
# ==========================================

def get_theme():

    settings = load_settings()

    theme_name = settings["Theme"]

    return THEMES.get(
        theme_name,
        THEMES["Dark Academia"]
    )


# ==========================================
# CHANGE THEME
# ==========================================

def change_theme(theme_name):

    if theme_name not in THEMES:
        return False

    settings = load_settings()

    settings["Theme"] = theme_name

    return save_settings(settings)


# ==========================================
# GET ALL THEME NAMES
# ==========================================

def get_theme_names():

    return list(THEMES.keys())
