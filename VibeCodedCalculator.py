import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Pastel Calculator")
        self.root.geometry("330x460")
        self.root.resizable(False, False)
        root.bind("<Key>", self.key_input)

        # --- Colour palette ---
        self.bg = "#DFFFD6"        # Light pastel green background
        self.frame_bg = "#FFCCE5"  # Soft pastel pink frame
        self.btn_bg = "#FFF7A3"    # Pastel yellow buttons
        self.display_bg = "#FFFFFF"

        # Window background
        root.configure(bg=self.bg)

        self.expression = ""

        # --- Display ---
        self.display_var = tk.StringVar()
        self.display = tk.Entry(
            root,
            textvariable=self.display_var,
            font=("Arial", 24),
            bd=0,
            bg=self.display_bg,
            fg="#333",
            width=14,
            justify="right",
            relief="flat",
            highlightthickness=2,
            highlightbackground="#ffffff"
        )
        self.display.pack(pady=15)

        # --- Button Frame (Pink) ---
        self.button_frame = tk.Frame(root, bg=self.frame_bg, bd=0)
        self.button_frame.pack(pady=10)

        # Button layout
        button_texts = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["C", "0", "=", "+"]
        ]

        for r, row in enumerate(button_texts):
            for c, char in enumerate(row):
                self.create_button(char, r, c)

    def create_button(self, char, row, col):
        button = tk.Button(
            self.button_frame,
            text=char,
            font=("Arial", 16),
            bg=self.btn_bg,    # Yellow buttons
            fg="#333",
            relief="flat",
            bd=1,
            padx=25,
            pady=20,
            command=lambda: self.click(char)
        )
        button.grid(row=row, column=col, padx=5, pady=5)

    def click(self, char):
        if char == "C":
            self.expression = ""
            self.display_var.set("")
            return

        if char == "=":
            try:
                result = str(eval(self.expression))
                self.display_var.set(result)
                self.expression = result
            except Exception:
                self.display_var.set("Error")
                self.expression = ""
            return

        self.expression += str(char)
        self.display_var.set(self.expression)

    def key_input(self, event):
        key = event.char

        # Accept digits and basic operators
        if key in "0123456789+-*/":
            self.expression += key
            self.display_var.set(self.expression)

        # Enter key performs calculation
        elif event.keysym == "Return":
            try:
                result = str(eval(self.expression))
                self.display_var.set(result)
                self.expression = result
            except Exception:
                self.display_var.set("Error")
                self.expression = ""

        # Backspace removes last character
        elif event.keysym == "BackSpace":
            self.expression = self.expression[:-1]
            self.display_var.set(self.expression)

        # ESC clears everything
        elif event.keysym == "Escape":
            self.expression = ""
            self.display_var.set("")

# Run app
if __name__ == "__main__":
    root = tk.Tk()
    Calculator(root)
    root.mainloop()
