
import customtkinter as ctk
import secrets
import string

from password_engine import analyze_password


# ==========================================
# APPLICATION CONFIGURATION
# ==========================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Password Strength Analyzer | Cyber Security")
app.geometry("1050x780")
app.minsize(950, 700)

BG = "#080F1E"
CARD = "#111D32"
CARD_LIGHT = "#172640"
BLUE = "#2589FF"
GREEN = "#00D68F"
RED = "#FF5263"
YELLOW = "#FFB547"
TEXT = "#F1F5F9"
MUTED = "#94A3B8"

app.configure(fg_color=BG)


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def copy_to_clipboard(value):
    if not value:
        return

    app.clipboard_clear()
    app.clipboard_append(value)
    app.update()

    status_label.configure(
        text="Copied to clipboard!",
        text_color=GREEN
    )


def toggle_password():
    if password_entry.cget("show") == "*":
        password_entry.configure(show="")
        visibility_button.configure(text="HIDE")
    else:
        password_entry.configure(show="*")
        visibility_button.configure(text="SHOW")


def clear_password():
    password_entry.delete(0, "end")
    update_analysis()

    status_label.configure(
        text="Password cleared.",
        text_color=MUTED
    )


# ==========================================
# PASSWORD ANALYSIS
# ==========================================

def update_analysis(event=None):

    password = password_entry.get()

    result = analyze_password(password)

    strength = result["strength"]

    colors = {
        "Weak": RED,
        "Medium": YELLOW,
        "Strong": GREEN,
        "Not Rated": MUTED
    }

    strength_color = colors.get(strength, MUTED)

    # Strength label
    strength_label.configure(
        text=f"STRENGTH: {strength.upper()}",
        text_color=strength_color
    )

    # Progress bar
    progress_values = {
        "Weak": 0.25,
        "Medium": 0.65,
        "Strong": 1.0,
        "Not Rated": 0
    }

    progress_bar.set(progress_values.get(strength, 0))
    progress_bar.configure(progress_color=strength_color)

    # Score
    score_label.configure(
        text=f"{result['score']} / 5 checks passed"
    )

    # Entropy
    entropy_value.configure(
        text=f"{result['entropy']} bits"
    )

    # Crack time
    crack_value.configure(
        text=result["crack_time"]
    )

    # Recommendations
    recommendations = result["suggestions"]

    suggestion_text.configure(
        state="normal"
    )

    suggestion_text.delete("1.0", "end")

    for item in recommendations:
        suggestion_text.insert("end", "  • " + item + "\n")

    suggestion_text.configure(
        state="disabled"
    )

    # Security warnings
    warnings = result["warnings"]

    warning_text.configure(
        state="normal"
    )

    warning_text.delete("1.0", "end")

    if warnings:

        for warning in warnings:
            warning_text.insert(
                "end",
                "  ⚠ " + warning + "\n"
            )

        warning_text.configure(
            text_color=RED
        )

    else:

        warning_text.insert(
            "end",
            "  No obvious warning patterns detected."
        )

        warning_text.configure(
            text_color=GREEN
        )

    warning_text.configure(
        state="disabled"
    )


# ==========================================
# SECURE PASSWORD GENERATOR
# ==========================================

def generate_password():

    length = int(length_slider.get())

    characters = ""

    selected_sets = []

    if uppercase_check.get():
        selected_sets.append(string.ascii_uppercase)

    if lowercase_check.get():
        selected_sets.append(string.ascii_lowercase)

    if numbers_check.get():
        selected_sets.append(string.digits)

    if symbols_check.get():
        selected_sets.append("!@#$%^&*()-_=+[]{}?")

    if not selected_sets:

        status_label.configure(
            text="Select at least one character type.",
            text_color=RED
        )

        return

    if length < len(selected_sets):

        status_label.configure(
            text="Increase length to include all selected types.",
            text_color=RED
        )

        return

    # Guarantee at least one character from each selected set
    generated = [
        secrets.choice(char_set)
        for char_set in selected_sets
    ]

    # Combine selected character sets
    for char_set in selected_sets:
        characters += char_set

    # Fill remaining positions securely
    while len(generated) < length:

        generated.append(
            secrets.choice(characters)
        )

    # Securely shuffle generated characters
    secrets.SystemRandom().shuffle(generated)

    password = "".join(generated)

    # Display generated password
    password_entry.delete(0, "end")
    password_entry.insert(0, password)

    update_analysis()

    status_label.configure(
        text="Secure password generated successfully!",
        text_color=GREEN
    )


def update_length_label(value):

    length_value.configure(
        text=str(int(float(value)))
    )


# ==========================================
# HEADER
# ==========================================

header = ctk.CTkFrame(
    app,
    fg_color="transparent"
)

header.pack(
    fill="x",
    padx=30,
    pady=(22, 10)
)

title = ctk.CTkLabel(
    header,
    text="🔐  PASSWORD SECURITY CENTER",
    font=("Arial", 27, "bold"),
    text_color=TEXT
)

title.pack(anchor="w")

subtitle = ctk.CTkLabel(
    header,
    text="PASSWORD STRENGTH ANALYSIS  •  SECURE GENERATION",
    font=("Arial", 11, "bold"),
    text_color=BLUE
)

subtitle.pack(anchor="w", pady=(5, 0))


# ==========================================
# MAIN CONTENT
# ==========================================

main_frame = ctk.CTkFrame(
    app,
    fg_color="transparent"
)

main_frame.pack(
    fill="both",
    expand=True,
    padx=25,
    pady=10
)

main_frame.grid_columnconfigure(0, weight=1)
main_frame.grid_columnconfigure(1, weight=1)
main_frame.grid_rowconfigure(0, weight=1)


# ==========================================
# LEFT PANEL - PASSWORD ANALYSIS
# ==========================================

analysis_card = ctk.CTkFrame(
    main_frame,
    fg_color=CARD,
    corner_radius=18
)

analysis_card.grid(
    row=0,
    column=0,
    sticky="nsew",
    padx=(0, 10)
)

analysis_card.grid_columnconfigure(0, weight=1)

ctk.CTkLabel(
    analysis_card,
    text="PASSWORD ANALYZER",
    font=("Arial", 17, "bold"),
    text_color=BLUE
).pack(anchor="w", padx=22, pady=(22, 5))

ctk.CTkLabel(
    analysis_card,
    text="Enter a password to analyze its security.",
    font=("Arial", 12),
    text_color=MUTED
).pack(anchor="w", padx=22, pady=(0, 15))


# Password input

password_entry = ctk.CTkEntry(
    analysis_card,
    height=45,
    font=("Arial", 15),
    placeholder_text="Enter your password...",
    show="*",
    fg_color=CARD_LIGHT,
    border_color="#29415F"
)

password_entry.pack(
    fill="x",
    padx=22,
    pady=5
)

password_entry.bind(
    "<KeyRelease>",
    update_analysis
)


# Password action buttons

action_frame = ctk.CTkFrame(
    analysis_card,
    fg_color="transparent"
)

action_frame.pack(
    fill="x",
    padx=22,
    pady=12
)

visibility_button = ctk.CTkButton(
    action_frame,
    text="SHOW",
    width=90,
    height=32,
    command=toggle_password,
    fg_color=CARD_LIGHT,
    hover_color="#29415F"
)

visibility_button.pack(
    side="left",
    padx=(0, 8)
)

clear_button = ctk.CTkButton(
    action_frame,
    text="CLEAR",
    width=90,
    height=32,
    command=clear_password,
    fg_color="#26364E",
    hover_color="#3A4C67"
)

clear_button.pack(side="left")


# Strength status

strength_label = ctk.CTkLabel(
    analysis_card,
    text="STRENGTH: NOT RATED",
    font=("Arial", 21, "bold"),
    text_color=MUTED
)

strength_label.pack(
    anchor="w",
    padx=22,
    pady=(18, 5)
)


progress_bar = ctk.CTkProgressBar(
    analysis_card,
    height=13,
    corner_radius=10,
    progress_color=BLUE,
    fg_color=CARD_LIGHT
)

progress_bar.pack(
    fill="x",
    padx=22,
    pady=8
)

progress_bar.set(0)


score_label = ctk.CTkLabel(
    analysis_card,
    text="0 / 5 checks passed",
    font=("Arial", 12),
    text_color=MUTED
)

score_label.pack(
    anchor="w",
    padx=22
)


# Entropy card

entropy_card = ctk.CTkFrame(
    analysis_card,
    fg_color=CARD_LIGHT,
    corner_radius=12
)

entropy_card.pack(
    fill="x",
    padx=22,
    pady=(20, 8)
)

ctk.CTkLabel(
    entropy_card,
    text="PASSWORD ENTROPY",
    font=("Arial", 11, "bold"),
    text_color=MUTED
).pack(anchor="w", padx=15, pady=(12, 3))

entropy_value = ctk.CTkLabel(
    entropy_card,
    text="0 bits",
    font=("Arial", 22, "bold"),
    text_color=BLUE
)

entropy_value.pack(anchor="w", padx=15, pady=(0, 12))


# Crack time card

crack_card = ctk.CTkFrame(
    analysis_card,
    fg_color=CARD_LIGHT,
    corner_radius=12
)

crack_card.pack(
    fill="x",
    padx=22,
    pady=8
)

ctk.CTkLabel(
    crack_card,
    text="ESTIMATED CRACK TIME",
    font=("Arial", 11, "bold"),
    text_color=MUTED
).pack(anchor="w", padx=15, pady=(12, 3))

crack_value = ctk.CTkLabel(
    crack_card,
    text="Not available",
    font=("Arial", 18, "bold"),
    text_color=GREEN
)

crack_value.pack(anchor="w", padx=15, pady=(0, 12))


# ==========================================
# RIGHT PANEL - PASSWORD GENERATOR
# ==========================================

generator_card = ctk.CTkFrame(
    main_frame,
    fg_color=CARD,
    corner_radius=18
)

generator_card.grid(
    row=0,
    column=1,
    sticky="nsew",
    padx=(10, 0)
)

ctk.CTkLabel(
    generator_card,
    text="SECURE PASSWORD GENERATOR",
    font=("Arial", 17, "bold"),
    text_color=BLUE
).pack(anchor="w", padx=22, pady=(22, 5))

ctk.CTkLabel(
    generator_card,
    text="Create a random password using secure randomness.",
    font=("Arial", 12),
    text_color=MUTED,
    wraplength=390
).pack(anchor="w", padx=22, pady=(0, 20))


# Password length

ctk.CTkLabel(
    generator_card,
    text="PASSWORD LENGTH",
    font=("Arial", 12, "bold"),
    text_color=TEXT
).pack(anchor="w", padx=22)


length_frame = ctk.CTkFrame(
    generator_card,
    fg_color="transparent"
)

length_frame.pack(
    fill="x",
    padx=22,
    pady=12
)

length_slider = ctk.CTkSlider(
    length_frame,
    from_=8,
    to=32,
    number_of_steps=24,
    command=update_length_label,
    progress_color=BLUE,
    button_color=BLUE
)

length_slider.pack(
    side="left",
    fill="x",
    expand=True,
    padx=(0, 12)
)

length_slider.set(16)

length_value = ctk.CTkLabel(
    length_frame,
    text="16",
    width=35,
    font=("Arial", 18, "bold"),
    text_color=GREEN
)

length_value.pack(side="right")


# Character options

ctk.CTkLabel(
    generator_card,
    text="CHARACTER OPTIONS",
    font=("Arial", 12, "bold"),
    text_color=TEXT
).pack(anchor="w", padx=22, pady=(15, 10))


uppercase_check = ctk.CTkCheckBox(
    generator_card,
    text="Uppercase letters (A-Z)",
    font=("Arial", 13),
    checkbox_width=19,
    checkbox_height=19,
    fg_color=BLUE,
    hover_color="#1766B5"
)

uppercase_check.pack(anchor="w", padx=25, pady=7)
uppercase_check.select()


lowercase_check = ctk.CTkCheckBox(
    generator_card,
    text="Lowercase letters (a-z)",
    font=("Arial", 13),
    checkbox_width=19,
    checkbox_height=19,
    fg_color=BLUE,
    hover_color="#1766B5"
)

lowercase_check.pack(anchor="w", padx=25, pady=7)
lowercase_check.select()


numbers_check = ctk.CTkCheckBox(
    generator_card,
    text="Numbers (0-9)",
    font=("Arial", 13),
    checkbox_width=19,
    checkbox_height=19,
    fg_color=BLUE,
    hover_color="#1766B5"
)

numbers_check.pack(anchor="w", padx=25, pady=7)
numbers_check.select()


symbols_check = ctk.CTkCheckBox(
    generator_card,
    text="Special characters",
    font=("Arial", 13),
    checkbox_width=19,
    checkbox_height=19,
    fg_color=BLUE,
    hover_color="#1766B5"
)

symbols_check.pack(anchor="w", padx=25, pady=7)
symbols_check.select()


# Generate button

generate_button = ctk.CTkButton(
    generator_card,
    text="GENERATE SECURE PASSWORD",
    height=46,
    font=("Arial", 13, "bold"),
    fg_color=BLUE,
    hover_color="#1766B5",
    command=generate_password
)

generate_button.pack(
    fill="x",
    padx=22,
    pady=(28, 12)
)


copy_button = ctk.CTkButton(
    generator_card,
    text="COPY PASSWORD",
    height=38,
    font=("Arial", 12, "bold"),
    fg_color="#176B55",
    hover_color="#128467",
    command=lambda: copy_to_clipboard(password_entry.get())
)

copy_button.pack(
    fill="x",
    padx=22,
    pady=5
)


# ==========================================
# BOTTOM PANEL - SECURITY RECOMMENDATIONS
# ==========================================

bottom_frame = ctk.CTkFrame(
    app,
    fg_color="transparent"
)

bottom_frame.pack(
    fill="x",
    padx=25,
    pady=(0, 8)
)

bottom_frame.grid_columnconfigure(0, weight=1)
bottom_frame.grid_columnconfigure(1, weight=1)


# Recommendations

recommendation_card = ctk.CTkFrame(
    bottom_frame,
    fg_color=CARD,
    corner_radius=14
)

recommendation_card.grid(
    row=0,
    column=0,
    sticky="nsew",
    padx=(0, 8)
)

ctk.CTkLabel(
    recommendation_card,
    text="SECURITY RECOMMENDATIONS",
    font=("Arial", 12, "bold"),
    text_color=BLUE
).pack(anchor="w", padx=15, pady=(12, 5))

suggestion_text = ctk.CTkTextbox(
    recommendation_card,
    height=75,
    font=("Arial", 12),
    fg_color="transparent",
    text_color=TEXT,
    wrap="word"
)

suggestion_text.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=(0, 8)
)

suggestion_text.configure(state="disabled")


# Warnings

warning_card = ctk.CTkFrame(
    bottom_frame,
    fg_color=CARD,
    corner_radius=14
)

warning_card.grid(
    row=0,
    column=1,
    sticky="nsew",
    padx=(8, 0)
)

ctk.CTkLabel(
    warning_card,
    text="SECURITY WARNINGS",
    font=("Arial", 12, "bold"),
    text_color=RED
).pack(anchor="w", padx=15, pady=(12, 5))

warning_text = ctk.CTkTextbox(
    warning_card,
    height=75,
    font=("Arial", 12),
    fg_color="transparent",
    text_color=GREEN,
    wrap="word"
)

warning_text.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=(0, 8)
)

warning_text.configure(state="disabled")


# ==========================================
# FOOTER
# ==========================================

footer = ctk.CTkFrame(
    app,
    fg_color="transparent"
)

footer.pack(
    fill="x",
    padx=25,
    pady=(0, 12)
)

status_label = ctk.CTkLabel(
    footer,
    text="SYSTEM READY  |  OFFLINE SECURITY ANALYSIS",
    font=("Arial", 10, "bold"),
    text_color=GREEN
)

status_label.pack(side="left")

ctk.CTkLabel(
    footer,
    text="PASSWORD SECURITY ANALYZER  |  PYTHON",
    font=("Arial", 10),
    text_color=MUTED
).pack(side="right")


# ==========================================
# START APPLICATION
# ==========================================

update_analysis()

app.mainloop()
