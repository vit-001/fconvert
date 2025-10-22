
import tkinter as tk
from tkinter import ttk
from typing import List, Dict, Optional

class CheckboxFrame(ttk.LabelFrame):
    def __init__(self, parent, title="Checkboxes", items=None,
                 max_height=None, select_all_buttons=True, **kwargs):
        super().__init__(parent, text=title, **kwargs)

        self.checkbox_vars: Dict[str, tk.BooleanVar] = {}
        self.checkboxes: Dict[str, ttk.Checkbutton] = {}

        # Создаем элементы управления если нужно
        if select_all_buttons:
            self.create_control_buttons()

        # Создаем область с прокруткой
        self.create_scrollable_area(max_height)

        # Добавляем начальные элементы
        if items:
            for item in items:
                self.add_checkbox(item)

    def create_control_buttons(self):
        """Создает кнопки управления"""
        button_frame = ttk.Frame(self)
        button_frame.pack(fill="x", padx=5, pady=5)

        ttk.Button(button_frame, text="Выбрать все",
                   command=self.select_all).pack(side="left", padx=2)
        ttk.Button(button_frame, text="Снять все",
                   command=self.deselect_all).pack(side="left", padx=2)
        # ttk.Button(button_frame, text="Обновить",
        #            command=self.update_display).pack(side="right", padx=2)

    def create_scrollable_area(self, max_height=None):
        """Создает прокручиваемую область для чекбоксов"""
        # Основной контейнер
        container = ttk.Frame(self)
        container.pack(fill="both", expand=True, padx=5, pady=5)

        # Canvas и Scrollbar
        self.canvas = tk.Canvas(container, height=max_height)
        scrollbar = ttk.Scrollbar(container, orient="vertical", command=self.canvas.yview)

        # Фрейм для чекбоксов
        self.checkbox_frame = ttk.Frame(self.canvas)

        # Настройка Canvas
        self.canvas.configure(yscrollcommand=scrollbar.set)
        self.canvas_window = self.canvas.create_window((0, 0), window=self.checkbox_frame, anchor="nw")

        # Упаковка
        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Привязка событий
        self.checkbox_frame.bind("<Configure>", self._on_frame_configure)
        self.canvas.bind("<Configure>", self._on_canvas_configure)

    def _on_frame_configure(self, event):
        """Обновляет область прокрутки"""
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def _on_canvas_configure(self, event):
        """Обновляет ширину внутреннего фрейма"""
        self.canvas.itemconfig(self.canvas_window, width=event.width)

    def add_checkbox(self, text: str, default: bool = False) -> bool:
        """Добавляет чекбокс"""
        if text in self.checkboxes:
            return False

        var = tk.BooleanVar(value=default)
        checkbox = ttk.Checkbutton(
            self.checkbox_frame,
            text=text,
            variable=var,
            command=self._on_checkbox_change
        )
        checkbox.pack(anchor="w", pady=1, padx=5)

        self.checkboxes[text] = checkbox
        self.checkbox_vars[text] = var

        self.update_display()
        return True

    def _on_checkbox_change(self):
        """Вызывается при изменении состояния чекбокса"""
        # Можно переопределить в дочерних классах
        pass

    def update_display(self):
        """Обновляет отображение (для переопределения)"""
        pass

    def remove_checkbox(self, text: str) -> bool:
        """Удаляет чекбокс"""
        if text in self.checkboxes:
            self.checkboxes[text].destroy()
            del self.checkboxes[text]
            del self.checkbox_vars[text]
            self.update_display()
            return True
        return False

    def get_selected(self) -> List[str]:
        """Возвращает выбранные элементы"""
        return [text for text, var in self.checkbox_vars.items() if var.get()]

    def get_all_items(self) -> List[str]:
        """Возвращает все элементы"""
        return list(self.checkboxes.keys())

    def select_all(self):
        """Выбирает все чекбоксы"""
        for var in self.checkbox_vars.values():
            var.set(True)
        self._on_checkbox_change()

    def deselect_all(self):
        """Снимает выбор со всех чекбоксов"""
        for var in self.checkbox_vars.values():
            var.set(False)
        self._on_checkbox_change()

    def set_items(self, items: List[str]):
        """Устанавливает новый набор элементов"""
        self.clear()
        for item in items:
            self.add_checkbox(item)

    def clear(self):
        """Очищает все чекбоксы"""
        for checkbox in self.checkboxes.values():
            checkbox.destroy()
        self.checkboxes.clear()
        self.checkbox_vars.clear()
        self.update_display()

    def get_state(self) -> Dict[str, bool]:
        """Возвращает состояние всех чекбоксов"""
        return {text: var.get() for text, var in self.checkbox_vars.items()}

    def set_state(self, state: Dict[str, bool]):
        """Устанавливает состояние чекбоксов"""
        for text, value in state.items():
            if text in self.checkbox_vars:
                self.checkbox_vars[text].set(value)


class DynamicCheckboxFrame(CheckboxFrame):
    def __init__(self, parent, title="", items=None, **kwargs):
        super().__init__(parent, title, items, **kwargs)

        # Добавляем поле для ввода новых элементов
        self.add_input_field()

    def add_input_field(self):
        """Добавляет поле для ввода новых элементов"""
        input_frame = ttk.Frame(self)
        input_frame.pack(fill="x", padx=5, pady=5)

        self.entry = ttk.Entry(input_frame)
        self.entry.pack(side="left", fill="x", expand=True, padx=2)
        self.entry.bind("<Return>", lambda e: self.add_from_entry())

        ttk.Button(input_frame, text="Добавить",
                   command=self.add_from_entry).pack(side="right", padx=2)

    def add_from_entry(self):
        """Добавляет элемент из поля ввода"""
        text = self.entry.get().strip()
        if text:
            self.add_checkbox(text)
            self.entry.delete(0, tk.END)


# Использование
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Dynamic Checkbox Frame")

    frame = DynamicCheckboxFrame(root, title="Мои задачи")
    frame.pack(fill="both", expand=True, padx=10, pady=10)

    root.mainloop()

