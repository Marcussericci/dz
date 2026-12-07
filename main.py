import tkinter as tk
from tkinter import messagebox


class Calculator:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Калькулятор Pro")
        self.window.geometry("340x520")
        self.window.resizable(False, False)
        self.history = []
        self.build_ui()

    def build_ui(self):
        self.entry = tk.Entry(self.window, font=("Arial", 22),
                              justify="right", bd=2)
        self.entry.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=10, pady=10)

        self.history_list = tk.Listbox(self.window, font=("Consolas", 11), height=5)
        self.history_list.grid(row=1, column=0, columnspan=4, sticky="nsew", padx=10, pady=5)

        buttons = [
            ("7", "8", "9", "/"),
            ("4", "5", "6", "*"),
            ("1", "2", "3", "-"),
            ("C", "0", "=", "+"),
        ]
        for r, row in enumerate(buttons, start=2):
            for c, text in enumerate(row):
                cmd = self.get_command(text)
                tk.Button(self.window, text=text, font=("Arial", 16), command=cmd,
                          width=5, height=2).grid(row=r, column=c, sticky="nsew", padx=3, pady=3)

        for i in range(4):
            self.window.columnconfigure(i, weight=1)

    def get_command(self, text):
        if text == "C":
            return self.clear
        if text == "=":
            return self.equals
        return lambda: self.add_char(text)

    def add_char(self, char):
        self.entry.insert(tk.END, char)

    def clear(self):
        self.entry.delete(0, tk.END)

    def equals(self):
        expr = self.entry.get()
        if not expr:
            return
        try:
            result = self.safe_eval(expr)
        except ZeroDivisionError:
            messagebox.showerror("Ошибка", "Деление на ноль невозможно")
            return
        except Exception:
            messagebox.showerror("Ошибка", "Некорректное выражение")
            return
        record = f"{expr} = {result}"
        self.history.append(record)
        self.history_list.insert(0, record)
        self.entry.delete(0, tk.END)
        self.entry.insert(0, str(result))

    def safe_eval(self, expr):
        # Проверяем, что в строке только числа и разрешённые знаки
        allowed = set("0123456789.+-*/() ")
        if not set(expr).issubset(allowed):
            raise ValueError("Недопустимые символы")
        return eval(expr)

    def run(self):
        self.window.mainloop()


if __name__ == "__main__":
    Calculator().run()