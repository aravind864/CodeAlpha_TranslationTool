"""
Language Translation Tool - GUI
---------------------------------
A simple desktop UI where the user can enter text, pick a source and
target language, and get the translated text. Uses Google Translate
under the hood (via deep-translator), with a small offline fallback if
there's no internet connection (see translator_core.py).

Usage:
    python gui_app.py
"""
import tkinter as tk
from tkinter import ttk, messagebox

from translator_core import translate_text, get_supported_languages

COMMON_LANGUAGES = [
    "english", "spanish", "french", "german", "hindi", "italian",
    "portuguese", "russian", "japanese", "chinese (simplified)",
    "korean", "arabic", "bengali", "tamil", "telugu", "dutch",
]


class TranslatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Language Translation Tool")
        self.root.geometry("560x480")
        self.root.configure(bg="#f4f6f8")

        self.lang_map = get_supported_languages()  # {name: code}
        names = [n for n in COMMON_LANGUAGES if n in self.lang_map] or list(self.lang_map.keys())

        header = tk.Label(
            root, text="🌐 Language Translator", font=("Segoe UI", 16, "bold"),
            bg="#2c3e50", fg="white", pady=12
        )
        header.pack(fill="x")

        body = tk.Frame(root, bg="#f4f6f8")
        body.pack(fill="both", expand=True, padx=16, pady=16)

        # Language selectors
        lang_frame = tk.Frame(body, bg="#f4f6f8")
        lang_frame.pack(fill="x", pady=(0, 12))

        tk.Label(lang_frame, text="From:", bg="#f4f6f8", font=("Segoe UI", 10)).grid(row=0, column=0, sticky="w")
        self.source_var = tk.StringVar(value="english")
        self.source_combo = ttk.Combobox(lang_frame, textvariable=self.source_var, values=names, state="readonly", width=20)
        self.source_combo.grid(row=0, column=1, padx=(4, 20))

        tk.Label(lang_frame, text="To:", bg="#f4f6f8", font=("Segoe UI", 10)).grid(row=0, column=2, sticky="w")
        self.target_var = tk.StringVar(value="spanish")
        self.target_combo = ttk.Combobox(lang_frame, textvariable=self.target_var, values=names, state="readonly", width=20)
        self.target_combo.grid(row=0, column=3, padx=4)

        swap_btn = tk.Button(lang_frame, text="⇄ Swap", command=self.swap_languages, relief="flat", bg="#dfe6e9")
        swap_btn.grid(row=0, column=4, padx=(20, 0))

        # Input box
        tk.Label(body, text="Enter text:", bg="#f4f6f8", font=("Segoe UI", 10, "bold")).pack(anchor="w")
        self.input_text = tk.Text(body, height=6, font=("Segoe UI", 11), wrap="word", relief="solid", borderwidth=1)
        self.input_text.pack(fill="both", expand=True, pady=(4, 12))

        translate_btn = tk.Button(
            body, text="Translate", command=self.do_translate,
            bg="#2c3e50", fg="white", font=("Segoe UI", 11, "bold"), relief="flat", pady=6
        )
        translate_btn.pack(fill="x", pady=(0, 12))

        # Output box
        out_header = tk.Frame(body, bg="#f4f6f8")
        out_header.pack(fill="x")
        tk.Label(out_header, text="Translation:", bg="#f4f6f8", font=("Segoe UI", 10, "bold")).pack(side="left")
        copy_btn = tk.Button(out_header, text="📋 Copy", command=self.copy_output, relief="flat", bg="#dfe6e9")
        copy_btn.pack(side="right")

        self.output_text = tk.Text(body, height=6, font=("Segoe UI", 11), wrap="word", relief="solid", borderwidth=1, bg="#eef6ee")
        self.output_text.pack(fill="both", expand=True, pady=(4, 0))

        self.status_var = tk.StringVar(value="Ready.")
        status_label = tk.Label(root, textvariable=self.status_var, bg="#f4f6f8", fg="#666", anchor="w", padx=10)
        status_label.pack(fill="x", side="bottom")

    def swap_languages(self):
        s, t = self.source_var.get(), self.target_var.get()
        self.source_var.set(t)
        self.target_var.set(s)

    def do_translate(self):
        text = self.input_text.get("1.0", "end").strip()
        if not text:
            messagebox.showinfo("Input needed", "Please enter some text to translate.")
            return

        source_code = self.lang_map.get(self.source_var.get(), "en")
        target_code = self.lang_map.get(self.target_var.get(), "es")

        self.status_var.set("Translating...")
        self.root.update_idletasks()

        result = translate_text(text, source=source_code, target=target_code)

        self.output_text.delete("1.0", "end")
        self.output_text.insert("1.0", result.text)

        if result.used_offline_fallback:
            self.status_var.set("⚠ No internet detected — used offline fallback (limited phrases only).")
        else:
            self.status_var.set("✓ Translated using Google Translate.")

    def copy_output(self):
        text = self.output_text.get("1.0", "end").strip()
        if text:
            self.root.clipboard_clear()
            self.root.clipboard_append(text)
            self.status_var.set("Copied to clipboard!")


if __name__ == "__main__":
    root = tk.Tk()
    app = TranslatorApp(root)
    root.mainloop()
