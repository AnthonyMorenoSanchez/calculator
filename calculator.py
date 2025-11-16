import tkinter as tk
from math import log, e, pow

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Interactive Calculator")
        self.expression = ""

        # Entry widget to display the current expression
        self.entry = tk.Entry(root, width=40, borderwidth=5, font=("Arial", 14))
        self.entry.grid(row=0, column=0, columnspan=4)

        # Buttons for digits and operations
        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3),
            ('C', 5, 0), ('log', 5, 1), ('e', 5, 2), ('^', 5, 3)
        ]

        for (text, row, col) in buttons:
            tk.Button(root, text=text, width=10, height=2, command=lambda t=text: self.on_button_click(t)).grid(row=row, column=col)

    def on_button_click(self, char):
        if char == "=":
            try:
                self.expression = str(eval(self.expression))
                self.entry.delete(0, tk.END)
                self.entry.insert(0, self.expression)
            except Exception as e:
                self.entry.delete(0, tk.END)
                self.entry.insert(0, "Error")
        elif char == "C":
            self.expression = ""
            self.entry.delete(0, tk.END)
        elif char == "log":
            try:
                self.expression = str(log(float(self.expression)))
                self.entry.delete(0, tk.END)
                self.entry.insert(0, self.expression)
            except Exception as e:
                self.entry.delete(0, tk.END)
                self.entry.insert(0, "Error")
        elif char == "e":
            self.expression += str(e)
            self.entry.delete(0, tk.END)
            self.entry.insert(0, self.expression)
        elif char == "^":
            self.expression += "**"
            self.entry.delete(0, tk.END)
            self.entry.insert(0, self.expression)
        else:
            self.expression += char
            self.entry.delete(0, tk.END)
            self.entry.insert(0, self.expression)

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()