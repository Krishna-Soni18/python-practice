import ast
import operator
import tkinter as tk

BG_COLOR = "#cb464e"
BUTTON_COLOR = "#ffffff"
FONT = "Arial"

OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}

BUTTON_LAYOUT = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["C", "0", ".", "+"],
    ["⌫", "="],
]

OPERATORS = set("+-*/")


def safe_eval(expression):
    """Evaluate a math expression using only whitelisted operations."""

    def calculate(node):
        if isinstance(node, ast.Expression):
            return calculate(node.body)
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            return OPS[type(node.op)](calculate(node.left), calculate(node.right))
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return -calculate(node.operand)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.UAdd):
            return calculate(node.operand)
        raise ValueError("Invalid expression")

    return calculate(ast.parse(expression, mode="eval"))


def format_result(result):
    if isinstance(result, float) and result.is_integer():
        return int(result)
    if isinstance(result, float):
        return f"{result:.10g}"
    return result


class Calculator:
    def __init__(self, root):
        self.root = root
        self.entry = self._build_entry()
        self._build_buttons()
        self._bind_keys()

    def _build_entry(self):
        entry = tk.Entry(self.root, font=(FONT, 22), justify="right")
        entry.pack(fill="x", padx=10, pady=15, ipady=10)
        entry.focus_set()
        return entry

    def _build_buttons(self):
        for row in BUTTON_LAYOUT:
            frame = tk.Frame(self.root, bg=BG_COLOR)
            frame.pack(expand=True, fill="both")
            for label in row:
                tk.Button(
                    frame,
                    text=label,
                    font=(FONT, 16, "bold"),
                    bg=BUTTON_COLOR,
                    fg="black",
                    command=lambda l=label: self._on_button(l),
                ).pack(side="left", expand=True, fill="both", padx=3, pady=3)

    def _bind_keys(self):
        self.entry.bind("<Return>", lambda e: self.calculate())
        self.entry.bind("<KP_Enter>", lambda e: self.calculate())
        self.entry.bind("<Escape>", lambda e: self.clear())

    def _on_button(self, label):
        if label == "C":
            self.clear()
        elif label == "⌫":
            self.backspace()
        elif label == "=":
            self.calculate()
        else:
            self.click(label)

    def _reset_if_error(self):
        if self.entry.get() == "Error":
            self.entry.delete(0, tk.END)

    def click(self, value):
        self._reset_if_error()
        current = self.entry.get()

        if value in "+*/" and (not current or current[-1] in OPERATORS):
            return
        if value == "-" and current.endswith("-"):
            return
        if value == "." and self._current_number_has_dot(current):
            return

        self.entry.insert(tk.END, value)
        self.entry.focus_set()

    @staticmethod
    def _current_number_has_dot(current):
        last_number = current
        for op in OPERATORS:
            last_number = last_number.replace(op, " ")
        parts = last_number.split()
        return bool(parts) and "." in parts[-1]

    def clear(self):
        self.entry.delete(0, tk.END)
        self.entry.focus_set()

    def backspace(self):
        current = self.entry.get()
        self.entry.delete(0, tk.END)
        self.entry.insert(0, current[:-1])
        self.entry.focus_set()

    def calculate(self):
        expression = self.entry.get().strip()
        if not expression:
            return

        try:
            result = format_result(safe_eval(expression))
        except (SyntaxError, ZeroDivisionError, ValueError,
                TypeError, OverflowError, MemoryError):
            result = "Error"

        self.entry.delete(0, tk.END)
        self.entry.insert(0, str(result))
        self.entry.focus_set()


def main():
    root = tk.Tk()
    root.title("My Calculator")
    root.geometry("350x450")
    root.resizable(False, False)
    root.configure(bg=BG_COLOR)
    root.minsize(300, 400)
    Calculator(root)
    root.mainloop()


if __name__ == "__main__":
    main()
