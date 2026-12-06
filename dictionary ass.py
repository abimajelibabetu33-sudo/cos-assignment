
import tkinter as tk
from tkinter import ttk

# ORIGINAL DICTIONARIES

igala_dict = {
    "good morning": "ọlọdudu",
    "good afternoon": "ọlọsan",
    "good evening": "ọlọlẹ",
    "thank you": "agba",
    "welcome": "ọlalẹ",
    "well done": "ọlukọlọ",
    "goodbye": "chẹ kọ",
    "father": "atah",
    "mother": "iye",
    "child": "ọma",
    "sibling": "ọmaye",
    "husband": "ọkọ",
    "wife": "ọya",
    "friend": "onuku",
    "water": "omi",
    "food": "ujẹnwu",
    "yam": "uchu",
    "beans": "ẹgwa",
    "rice": "ochikapa",
    "house": "unyi",
}

hausa_dict = {
    "good morning": "ina kwana",
    "good afternoon": "ina wuni",
    "good evening": "barka da yamma",
    "thank you": "na gode",
    "welcome": "maraba",
    "well done": "sannu da aiki",
    "goodbye": "sai an jima",
    "father": "uba",
    "mother": "uwa",
    "child": "yaro",
    "sibling": "dan uwa",
    "husband": "miji",
    "wife": "mata",
    "friend": "aboki",
    "water": "ruwa",
    "food": "abinci",
    "yam": "doya",
    "beans": "wake",
    "rice": "shinkafa",
    "house": "gida",
}

spanish_dict = {
    "good morning": "buenos días",
    "good afternoon": "buenas tardes",
    "good evening": "buenas noches",
    "thank you": "gracias",
    "welcome": "bienvenido",
    "well done": "bien hecho",
    "goodbye": "adiós",
    "father": "padre",
    "mother": "madre",
    "child": "niño",
    "sibling": "hermano",
    "husband": "esposo",
    "wife": "esposa",
    "friend": "amigo",
    "water": "agua",
    "food": "comida",
    "yam": "ñame",
    "beans": "frijoles",
    "rice": "arroz",
    "house": "casa",
}

japanese_dict = {
    "good morning": "ohayou gozaimasu",
    "good afternoon": "konnichiwa",
    "good evening": "konbanwa",
    "thank you": "arigatou",
    "welcome": "youkoso",
    "well done": "otsukaresama",
    "goodbye": "sayounara",
    "father": "otousan",
    "mother": "okaasan",
    "child": "kodomo",
    "sibling": "kyoudai",
    "husband": "otto",
    "wife": "tsuma",
    "friend": "tomodachi",
    "water": "mizu",
    "food": "tabemono",
    "yam": "yamaimo",
    "beans": "mame",
    "rice": "gohan",
    "house": "ie",
}

# ALL DICTIONARIES
all_dictionaries = {
    "Igala": igala_dict,
    "Hausa": hausa_dict,
    "Spanish": spanish_dict,
    "Japanese": japanese_dict,
}

# MAIN WINDOW
root = tk.Tk()
root.title("NAIJA TRANSLATION")
root.geometry("400x450")
root.resizable(False, False)

# HEADING
heading = tk.Label(
    root,
    text="NAIJA TRANSLATION",
    font=("Arial", 20, "bold")
)
heading.pack(pady=25)

# LANGUAGE SELECTION
tk.Label(
    root,
    text="Select Language:",
    font=("Arial", 12)
).pack()

language = tk.StringVar()
language.set("Igala")

language_menu = ttk.Combobox(
    root,
    textvariable=language,
    values=list(all_dictionaries.keys()),
    state="readonly",
    font=("Arial", 12)
)
language_menu.pack(pady=15)

# WORD INPUT
tk.Label(
    root,
    text="Enter English Word:",
    font=("Arial", 12)
).pack(pady=5)

word_input = tk.Entry(
    root,
    font=("Arial", 14),
    width=25
)
word_input.pack(pady=10)

# TRANSLATION DISPLAY
tk.Label(
    root,
    text="Translated Word:",
    font=("Arial", 12)
).pack(pady=5)

result = tk.Label(
    root,
    text="",
    font=("Arial", 16, "bold"),
    fg="blue"
)
result.pack(pady=15)

# TRANSLATION FUNCTION
def translate():
    word = word_input.get().lower().strip()

    selected_language = language.get()
    selected_dict = all_dictionaries[selected_language]

    if word in selected_dict:
        result.config(
            text=selected_dict[word],
            fg="blue"
        )
    else:
        result.config(
            text="Word NOT FOUND!",
            fg="red"
        )

# TRANSLATE BUTTON
translate_button = tk.Button(
    root,
    text="TRANSLATE",
    font=("Arial", 12, "bold"),
    command=translate,
    bg="blue",
    fg="white",
    width=15
)
translate_button.pack(pady=15)

# RUN WINDOW
root.mainloop()
