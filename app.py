import customtkinter as ctk

ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("My First Desktop App")
        self.geometry("500x420")
        self.resizable(False, False)
        self._build_ui()

    def _build_ui(self):
        # ── Name row ──────────────────────────────────────────────────────
        name_frame = ctk.CTkFrame(self, fg_color="transparent")
        name_frame.pack(padx=20, pady=(20, 10), fill="x")

        ctk.CTkLabel(name_frame, text="Your name:").pack(side="left")
        self.name_entry = ctk.CTkEntry(name_frame, placeholder_text="Enter your name")
        self.name_entry.pack(side="left", padx=10, expand=True, fill="x")
        ctk.CTkButton(name_frame, text="Let's go!", width=90,
                      command=self.on_greet).pack(side="left")

        # ── Action buttons ────────────────────────────────────────────────
        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(padx=20, pady=10, fill="x")

        for text, cmd in [
            ("Tell a Joke", self.on_joke),
            ("Reverse a Word", self.on_reverse),
            ("Add Numbers", self.on_add),
        ]:
            ctk.CTkButton(btn_frame, text=text, command=cmd).pack(
                side="left", padx=5, expand=True, fill="x"
            )

        # ── Output area ───────────────────────────────────────────────────
        ctk.CTkLabel(self, text="Output", anchor="w").pack(
            padx=20, pady=(10, 0), fill="x"
        )
        self.output = ctk.CTkTextbox(self, height=240, state="disabled")
        self.output.pack(padx=20, pady=(4, 20), fill="both", expand=True)

    # ── Helpers ───────────────────────────────────────────────────────────

    def _write(self, text: str):
        self.output.configure(state="normal")
        self.output.insert("end", text + "\n")
        self.output.see("end")
        self.output.configure(state="disabled")

    def _ask(self, prompt: str) -> str | None:
        dialog = ctk.CTkInputDialog(text=prompt, title="Input")
        return dialog.get_input()

    # ── Button handlers ───────────────────────────────────────────────────

    def on_greet(self):
        name = self.name_entry.get().strip() or "friend"
        self._write(f"Hello, {name}! Welcome to your first desktop app.")

    def on_joke(self):
        self._write("Why do programmers prefer dark mode?")
        self._write("Because light attracts bugs!\n")

    def on_reverse(self):
        word = self._ask("Enter a word to reverse:")
        if word is not None:
            self._write(f"Reversed: {word[::-1]}\n")

    def on_add(self):
        a_str = self._ask("Enter the first number:")
        if a_str is None:
            return
        b_str = self._ask("Enter the second number:")
        if b_str is None:
            return
        try:
            a, b = float(a_str), float(b_str)
            self._write(f"{a} + {b} = {a + b}\n")
        except ValueError:
            self._write("Please enter valid numbers.\n")


if __name__ == "__main__":
    App().mainloop()
