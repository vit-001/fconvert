import tkinter as tk
from tkinter import ttk, messagebox


class AdvancedDynamicCheckboxes:
    def __init__(self, root):
        self.root = root
        self.root.title("Расширенные динамические чекбоксы")

        self.checkbox_vars = []
        self.checkboxes = []

        self.create_controls()
        self.create_checkbox_area()

        # Загружаем начальные данные
        self.load_initial_data()

    def create_controls(self):
        """Создает панель управления"""
        control_frame = ttk.Frame(self.root)
        control_frame.pack(fill=tk.X, padx=10, pady=10)

        # Поле ввода
        ttk.Label(control_frame, text="Новый пункт:").pack(side=tk.LEFT)
        self.entry = ttk.Entry(control_frame, width=25)
        self.entry.pack(side=tk.LEFT, padx=5)
        self.entry.bind('<Return>', lambda e: self.add_checkbox())

        # Кнопки
        ttk.Button(control_frame, text="➕ Добавить",
                   command=self.add_checkbox).pack(side=tk.LEFT, padx=2)
        ttk.Button(control_frame, text="🗑️ Удалить выбранные",
                   command=self.remove_selected).pack(side=tk.LEFT, padx=2)
        ttk.Button(control_frame, text="📋 Показать выбранные",
                   command=self.show_selected).pack(side=tk.LEFT, padx=2)
        ttk.Button(control_frame, text="🧹 Очистить все",
                   command=self.clear_all).pack(side=tk.LEFT, padx=2)

    def create_checkbox_area(self):
        """Создает область с чекбоксами"""
        # Фрейм для чекбоксов
        self.checkbox_container = ttk.Frame(self.root)
        self.checkbox_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Метка количества
        self.count_label = ttk.Label(self.checkbox_container, text="Чекбоксов: 0")
        self.count_label.pack(anchor="w")

        # Фрейм с прокруткой
        # self.create_scrollable_frame()

    # def create_scrollable_frame(self):
        """Создает прокручиваемую область"""
        # Canvas и Scrollbar
        self.canvas = tk.Canvas(self.checkbox_container, height=300)
        scrollbar = ttk.Scrollbar(self.checkbox_container, orient="vertical", command=self.canvas.yview)

        # Фрейм для чекбоксов
        self.checkbox_frame = ttk.Frame(self.canvas)

        # Настройка Canvas
        self.canvas.configure(yscrollcommand=scrollbar.set)
        self.canvas.create_window((0, 0), window=self.checkbox_frame, anchor="nw", width=380)

        # Упаковка
        self.canvas.pack(side="left", fill="both", expand=True, pady=5)
        scrollbar.pack(side="right", fill="y", pady=5)

        # Привязка событий
        self.checkbox_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))

    def load_initial_data(self):
        """Загружает начальные данные"""
        initial_items = ["Python", "Tkinter", "Чекбоксы", "Динамические элементы"]
        for item in initial_items:
            self.entry.insert(0, item)
            self.add_checkbox()

    def add_checkbox(self):
        """Добавляет новый чекбокс"""
        text = self.entry.get().strip()
        if text:
            # Создаем переменную и чекбокс
            var = tk.BooleanVar()
            checkbox = ttk.Checkbutton(
                self.checkbox_frame,
                text=text,
                variable=var,
                command=self.update_count
            )
            checkbox.pack(anchor="w", pady=1)

            # Сохраняем в списках
            self.checkboxes.append((checkbox, var, text))
            self.checkbox_vars.append(var)

            # Очищаем поле и обновляем счетчик
            self.entry.delete(0, tk.END)
            self.update_count()

    def remove_selected(self):
        """Удаляет выбранные чекбоксы"""
        indices_to_remove = [i for i, (_, var, _) in enumerate(self.checkboxes) if var.get()]

        if not indices_to_remove:
            messagebox.showwarning("Внимание", "Не выбрано ни одного чекбокса для удаления")
            return

        # Удаляем в обратном порядке
        for i in sorted(indices_to_remove, reverse=True):
            self.checkboxes[i][0].destroy()
            self.checkboxes.pop(i)
            self.checkbox_vars.pop(i)

        self.update_count()

    def show_selected(self):
        """Показывает выбранные элементы"""
        selected = self.get_selected()
        if selected:
            messagebox.showinfo("Выбранные элементы", "\n".join(selected) if selected else "Ничего не выбрано")
        else:
            messagebox.showinfo("Выбранные элементы", "Ничего не выбрано")

    def clear_all(self):
        """Удаляет все чекбоксы"""
        if not self.checkboxes:
            return

        if messagebox.askyesno("Подтверждение", "Удалить все чекбоксы?"):
            for checkbox, _, _ in self.checkboxes:
                checkbox.destroy()
            self.checkboxes.clear()
            self.checkbox_vars.clear()
            self.update_count()

    def get_selected(self):
        """Возвращает список выбранных элементов"""
        return [text for _, var, text in self.checkboxes if var.get()]

    def update_count(self):
        """Обновляет счетчик чекбоксов"""
        total = len(self.checkboxes)
        selected = len(self.get_selected())
        self.count_label.config(text=f"Чекбоксов: {total} (выбрано: {selected})")


# Запуск приложения
if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("450x600")
    app = AdvancedDynamicCheckboxes(root)
    root.mainloop()