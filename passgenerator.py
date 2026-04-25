import tkinter as tk
from tkinter import ttk, messagebox
import random
import string

COLORS = {
    "bg": "#0f0f0f",
    "card": "#1a1a1a",
    "surface": "#252525",
    "text": "#e0e0e0",
    "text_secondary": "#a0a0a0",
    "accent": "#d4af37",
    "accent_hover": "#e6c84f",
    "success": "#2ecc71",
    "success_hover": "#27ae60",
    "border": "#2a2a2a"
}


class ModernPasswordGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Генератор паролей")
        self.root.geometry("600x720")
        self.root.configure(bg=COLORS["bg"])
        self.root.resizable(False, False)
        self.password_type = tk.StringVar(value="mixed")
        self.create_widgets()

    def create_widgets(self):
        main_container = tk.Frame(self.root, bg=COLORS["bg"])
        main_container.pack(fill="both", expand=True, padx=24, pady=24)

        title = tk.Label(main_container, text="Генератор паролей",
                         font=("Segoe UI", 22, "bold"), fg=COLORS["text"], bg=COLORS["bg"])
        title.pack(pady=(0, 5))

        subtitle = tk.Label(main_container, text="Надёжные пароли за секунду",
                            font=("Segoe UI", 11), fg=COLORS["text_secondary"], bg=COLORS["bg"])
        subtitle.pack(pady=(0, 20))

        type_frame = tk.Frame(main_container, bg=COLORS["bg"])
        type_frame.pack(fill="x", pady=(0, 20))

        type_label = tk.Label(type_frame, text="Тип пароля",
                              font=("Segoe UI", 10), fg=COLORS["text_secondary"], bg=COLORS["bg"])
        type_label.pack(anchor="w", pady=(0, 8))

        type_scroll_frame = tk.Frame(type_frame, bg=COLORS["bg"])
        type_scroll_frame.pack(fill="x")

        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Horizontal.TScrollbar",
                        background=COLORS["surface"],
                        troughcolor=COLORS["bg"],
                        bordercolor=COLORS["bg"],
                        arrowcolor=COLORS["text"],
                        gripcount=0)
        style.map("Horizontal.TScrollbar",
                  background=[("active", COLORS["accent"])])

        self.type_canvas = tk.Canvas(type_scroll_frame, bg=COLORS["bg"], height=50, highlightthickness=0)
        type_scrollbar = ttk.Scrollbar(type_scroll_frame, orient="horizontal",
                                       command=self.type_canvas.xview, style="Horizontal.TScrollbar")
        self.type_buttons_frame = tk.Frame(self.type_canvas, bg=COLORS["bg"])

        self.type_canvas.configure(xscrollcommand=type_scrollbar.set)
        self.type_canvas.create_window((0, 0), window=self.type_buttons_frame, anchor="nw")

        self.type_buttons_frame.bind("<Configure>",
                                     lambda e: self.type_canvas.configure(scrollregion=self.type_canvas.bbox("all")))

        self.type_canvas.pack(side="top", fill="x", expand=True)
        type_scrollbar.pack(side="bottom", fill="x")

        def on_type_mousewheel(event):
            self.type_canvas.xview_scroll(int(-1 * (event.delta / 120)), "units")

        self.type_canvas.bind("<MouseWheel>", on_type_mousewheel)
        self.type_canvas.bind("<Shift-MouseWheel>", on_type_mousewheel)

        self.type_buttons = {}
        types = [
            ("Только цифры", "digits"),
            ("Только буквы", "letters"),
            ("Буквы + цифры", "mixed"),
            ("Буквы + символы", "letters_symbols"),
            ("Цифры + символы", "digits_symbols"),
            ("Буквы + цифры + символы", "all")
        ]

        for text, value in types:
            btn = tk.Button(self.type_buttons_frame, text=text,
                            font=("Segoe UI", 10),
                            bg=COLORS["accent"] if value == "mixed" else COLORS["surface"],
                            fg=COLORS["bg"] if value == "mixed" else COLORS["text"],
                            activebackground=COLORS["surface"],
                            relief="flat", cursor="hand2",
                            padx=16, pady=8,
                            bd=0, highlightthickness=0,
                            command=lambda v=value: self.select_type(v))
            btn.pack(side="left", padx=(0, 10))
            self.type_buttons[value] = btn

        length_frame = tk.Frame(main_container, bg=COLORS["bg"])
        length_frame.pack(fill="x", pady=(0, 16))

        length_label = tk.Label(length_frame, text="Длина пароля",
                                font=("Segoe UI", 10), fg=COLORS["text_secondary"], bg=COLORS["bg"])
        length_label.pack(anchor="w", pady=(0, 6))

        self.length_entry = tk.Entry(length_frame,
                                     font=("Segoe UI", 13),
                                     bg=COLORS["surface"], fg=COLORS["text"],
                                     relief="flat", insertbackground=COLORS["accent"],
                                     bd=1, highlightthickness=0)
        self.length_entry.pack(fill="x", ipady=8)
        self.length_entry.insert(0, "12")

        count_frame = tk.Frame(main_container, bg=COLORS["bg"])
        count_frame.pack(fill="x", pady=(0, 24))

        count_label = tk.Label(count_frame, text="Количество паролей",
                               font=("Segoe UI", 10), fg=COLORS["text_secondary"], bg=COLORS["bg"])
        count_label.pack(anchor="w", pady=(0, 6))

        self.count_entry = tk.Entry(count_frame,
                                    font=("Segoe UI", 13),
                                    bg=COLORS["surface"], fg=COLORS["text"],
                                    relief="flat", insertbackground=COLORS["accent"],
                                    bd=1, highlightthickness=0)
        self.count_entry.pack(fill="x", ipady=8)
        self.count_entry.insert(0, "4")

        self.generate_btn = tk.Button(main_container,
                                      text="Сгенерировать пароли",
                                      font=("Segoe UI", 12, "bold"),
                                      bg=COLORS["accent"], fg=COLORS["bg"],
                                      activebackground=COLORS["accent_hover"],
                                      activeforeground=COLORS["bg"],
                                      relief="flat", cursor="hand2",
                                      pady=12,
                                      bd=0, highlightthickness=0,
                                      command=self.generate_passwords)
        self.generate_btn.pack(fill="x", pady=(0, 20))

        result_label = tk.Label(main_container, text="Сгенерированные пароли",
                                font=("Segoe UI", 10), fg=COLORS["text_secondary"], bg=COLORS["bg"])
        result_label.pack(anchor="w", pady=(0, 10))

        scroll_frame = tk.Frame(main_container, bg=COLORS["bg"])
        scroll_frame.pack(fill="both", expand=True)

        style.configure("Vertical.TScrollbar",
                        background=COLORS["surface"],
                        troughcolor=COLORS["bg"],
                        bordercolor=COLORS["bg"],
                        arrowcolor=COLORS["text"],
                        gripcount=0)
        style.map("Vertical.TScrollbar",
                  background=[("active", COLORS["accent"])])

        self.result_canvas = tk.Canvas(scroll_frame, bg=COLORS["bg"], highlightthickness=0)
        scrollbar = ttk.Scrollbar(scroll_frame, orient="vertical",
                                  command=self.result_canvas.yview, style="Vertical.TScrollbar")
        self.result_frame = tk.Frame(self.result_canvas, bg=COLORS["bg"])

        self.result_frame.bind("<Configure>",
                               lambda e: self.result_canvas.configure(scrollregion=self.result_canvas.bbox("all")))
        self.result_canvas.create_window((0, 0), window=self.result_frame, anchor="nw")
        self.result_canvas.configure(yscrollcommand=scrollbar.set)

        def on_mousewheel(event):
            self.result_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

        self.result_canvas.bind("<MouseWheel>", on_mousewheel)
        self.result_frame.bind("<MouseWheel>", on_mousewheel)

        self.result_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.show_welcome_message()

    def show_welcome_message(self):
        welcome_frame = tk.Frame(self.result_frame, bg=COLORS["bg"])
        welcome_frame.pack(fill="both", expand=True, pady=50)

        welcome_label = tk.Label(welcome_frame,
                                 text="✨ Готово к работе ✨\n\nНастройте параметры и нажмите\n«Сгенерировать пароли»",
                                 font=("Segoe UI", 12),
                                 fg=COLORS["text_secondary"],
                                 bg=COLORS["bg"],
                                 justify="center")
        welcome_label.pack()

    def select_type(self, value):
        self.password_type.set(value)

        for btn in self.type_buttons.values():
            btn.configure(bg=COLORS["surface"], fg=COLORS["text"])

        self.type_buttons[value].configure(bg=COLORS["accent"], fg=COLORS["bg"])

    def generate_single_password(self, pwd_type, length):
        if length <= 0:
            return None

        if pwd_type == "digits":
            characters = string.digits
            return ''.join(random.choice(characters) for _ in range(length))

        elif pwd_type == "letters":
            characters = string.ascii_letters
            return ''.join(random.choice(characters) for _ in range(length))

        elif pwd_type == "mixed":
            characters = string.ascii_letters + string.digits
            if length == 1:
                return random.choice(characters)
            password = [random.choice(string.ascii_letters), random.choice(string.digits)]
            for _ in range(length - 2):
                password.append(random.choice(characters))
            random.shuffle(password)
            return ''.join(password)

        elif pwd_type == "letters_symbols":
            characters = string.ascii_letters + string.punctuation
            if length == 1:
                return random.choice(characters)
            password = [random.choice(string.ascii_letters), random.choice(string.punctuation)]
            for _ in range(length - 2):
                password.append(random.choice(characters))
            random.shuffle(password)
            return ''.join(password)

        elif pwd_type == "digits_symbols":
            characters = string.digits + string.punctuation
            if length == 1:
                return random.choice(characters)
            password = [random.choice(string.digits), random.choice(string.punctuation)]
            for _ in range(length - 2):
                password.append(random.choice(characters))
            random.shuffle(password)
            return ''.join(password)

        else:
            characters = string.ascii_letters + string.digits + string.punctuation
            if length == 1:
                return random.choice(characters)
            if length >= 3:
                password = [
                    random.choice(string.ascii_letters),
                    random.choice(string.digits),
                    random.choice(string.punctuation)
                ]
                for _ in range(length - 3):
                    password.append(random.choice(characters))
                random.shuffle(password)
                return ''.join(password)
            else:
                return ''.join(random.choice(characters) for _ in range(length))

    def copy_to_clipboard(self, password, button):
        self.root.clipboard_clear()
        self.root.clipboard_append(password)
        self.root.update()

        original_text = button.cget("text")
        button.configure(text="✓ Скопировано!", bg="#27ae60")
        self.root.after(1500, lambda: button.configure(text=original_text, bg=COLORS["success"]))

    def generate_passwords(self):
        for widget in self.result_frame.winfo_children():
            widget.destroy()

        try:
            length = int(self.length_entry.get().strip())
            count = int(self.count_entry.get().strip())
        except ValueError:
            error_frame = tk.Frame(self.result_frame, bg=COLORS["bg"])
            error_frame.pack(fill="both", expand=True, pady=50)
            error_label = tk.Label(error_frame,
                                   text="❌ Ошибка\nВведите корректные числа",
                                   font=("Segoe UI", 12),
                                   fg=COLORS["accent"],
                                   bg=COLORS["bg"],
                                   justify="center")
            error_label.pack()
            return

        if length <= 0:
            error_frame = tk.Frame(self.result_frame, bg=COLORS["bg"])
            error_frame.pack(fill="both", expand=True, pady=50)
            error_label = tk.Label(error_frame,
                                   text="❌ Ошибка\nДлина пароля должна быть больше 0",
                                   font=("Segoe UI", 12),
                                   fg=COLORS["accent"],
                                   bg=COLORS["bg"],
                                   justify="center")
            error_label.pack()
            return

        if count <= 0:
            error_frame = tk.Frame(self.result_frame, bg=COLORS["bg"])
            error_frame.pack(fill="both", expand=True, pady=50)
            error_label = tk.Label(error_frame,
                                   text="❌ Ошибка\nКоличество паролей должно быть больше 0",
                                   font=("Segoe UI", 12),
                                   fg=COLORS["accent"],
                                   bg=COLORS["bg"],
                                   justify="center")
            error_label.pack()
            return

        if count > 30:
            if not messagebox.askyesno("Подтверждение", f"Сгенерировать {count} паролей?"):
                self.show_welcome_message()
                return

        pwd_type = self.password_type.get()

        passwords = []
        for i in range(count):
            pwd = self.generate_single_password(pwd_type, length)
            if pwd:
                passwords.append(pwd)

        if not passwords:
            error_frame = tk.Frame(self.result_frame, bg=COLORS["bg"])
            error_frame.pack(fill="both", expand=True, pady=50)
            error_label = tk.Label(error_frame,
                                   text="❌ Не удалось сгенерировать пароли\nПопробуйте другие параметры",
                                   font=("Segoe UI", 12),
                                   fg=COLORS["accent"],
                                   bg=COLORS["bg"],
                                   justify="center")
            error_label.pack()
            return

        header_frame = tk.Frame(self.result_frame, bg=COLORS["bg"])
        header_frame.pack(fill="x", pady=(0, 15))

        count_text = f"Сгенерировано {len(passwords)} паролей"
        count_label = tk.Label(header_frame,
                               text=count_text,
                               font=("Segoe UI", 11, "bold"),
                               fg=COLORS["accent"],
                               bg=COLORS["bg"])
        count_label.pack()

        for idx, pwd in enumerate(passwords, 1):
            card = tk.Frame(self.result_frame, bg=COLORS["card"], relief="flat")
            card.pack(fill="x", pady=4)
            card.configure(highlightthickness=1, highlightbackground=COLORS["border"])

            inner = tk.Frame(card, bg=COLORS["card"])
            inner.pack(fill="x", padx=12, pady=10)

            num_label = tk.Label(inner,
                                 text=f"#{idx:02d}",
                                 font=("Segoe UI", 10, "bold"),
                                 fg=COLORS["accent"],
                                 bg=COLORS["card"])
            num_label.pack(side="left")

            pwd_label = tk.Label(inner,
                                 text=pwd,
                                 font=("Consolas", 10),
                                 fg=COLORS["text"],
                                 bg=COLORS["card"])
            pwd_label.pack(side="left", padx=(10, 0))

            copy_btn = tk.Button(inner,
                                 text="Копировать",
                                 font=("Segoe UI", 9),
                                 bg=COLORS["success"],
                                 fg=COLORS["bg"],
                                 activebackground=COLORS["success_hover"],
                                 activeforeground=COLORS["bg"],
                                 relief="flat",
                                 cursor="hand2",
                                 padx=12,
                                 pady=4,
                                 bd=0,
                                 highlightthickness=0,
                                 command=lambda p=pwd, b=None: None)
            copy_btn.configure(command=lambda p=pwd, b=copy_btn: self.copy_to_clipboard(p, b))
            copy_btn.pack(side="right")

            def on_card_mousewheel(event):
                self.result_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

            card.bind("<MouseWheel>", on_card_mousewheel)
            inner.bind("<MouseWheel>", on_card_mousewheel)
            num_label.bind("<MouseWheel>", on_card_mousewheel)
            pwd_label.bind("<MouseWheel>", on_card_mousewheel)
            copy_btn.bind("<MouseWheel>", on_card_mousewheel)

        self.result_frame.update_idletasks()
        self.result_canvas.configure(scrollregion=self.result_canvas.bbox("all"))


if __name__ == "__main__":
    root = tk.Tk()
    app = ModernPasswordGenerator(root)
    root.mainloop()