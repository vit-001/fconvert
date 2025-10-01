# -*- coding: utf-8 -*-
__author__ = 'Nikitin'

import sys
import ezdxf


import tkinter as tk
from tkinter import filedialog, messagebox


class MainApplication(tk.Tk):
    def __init__(self):
        super().__init__()

        # Настройка главного окна
        self.title("Мое приложение")
        self.geometry("400x300")
        self.resizable(True, True)

        # Создание и размещение виджетов
        self.create_widgets()

    def create_widgets(self):
        # Фрейм для кнопок
        button_frame = tk.Frame(self)
        button_frame.pack(pady=20)

        # Кнопка 1
        self.button1 = tk.Button(
            button_frame,
            text="Кнопка 1",
            command=self.button1_click,
            width=15,
            height=2
        )
        self.button1.grid(row=0, column=0, padx=10, pady=5)

        # Кнопка 2
        self.button2 = tk.Button(
            button_frame,
            text="Кнопка 2",
            command=self.button2_click,
            width=15,
            height=2
        )
        self.button2.grid(row=0, column=1, padx=10, pady=5)

        # Кнопка 3
        self.button3 = tk.Button(
            button_frame,
            text="Кнопка 3",
            command=self.button3_click,
            width=15,
            height=2
        )
        self.button3.grid(row=1, column=0, padx=10, pady=5)

        # Кнопка 4
        self.button4 = tk.Button(
            button_frame,
            text="Кнопка 4",
            command=self.button4_click,
            width=15,
            height=2
        )
        self.button4.grid(row=1, column=1, padx=10, pady=5)

        # Кнопка для открытия файла
        self.open_file_button = tk.Button(
            self,
            text="Открыть файл",
            command=self.open_file,
            width=20,
            height=2,
            bg="lightblue"
        )
        self.open_file_button.pack(pady=20)

        # Текстовое поле для отображения информации
        self.text_widget = tk.Text(self, height=8, width=50)
        self.text_widget.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)

        # Добавляем scrollbar для текстового поля
        scrollbar = tk.Scrollbar(self.text_widget)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.text_widget.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.text_widget.yview)

    def button1_click(self):
        self.text_widget.insert(tk.END, "Нажата Кнопка 1\n")
        messagebox.showinfo("Информация", "Вы нажали Кнопку 1!")

    def button2_click(self):
        self.text_widget.insert(tk.END, "Нажата Кнопка 2\n")
        messagebox.showwarning("Предупреждение", "Вы нажали Кнопку 2!")

    def button3_click(self):
        self.text_widget.insert(tk.END, "Нажата Кнопка 3\n")
        # Очистка текстового поля
        self.text_widget.delete(1.0, tk.END)
        messagebox.showinfo("Очистка", "Текстовое поле очищено!")

    def button4_click(self):
        self.text_widget.insert(tk.END, "Нажата Кнопка 4\n")
        # Пример изменения текста в кнопке
        self.button4.config(text="Нажата!")
        self.after(1000, lambda: self.button4.config(text="Кнопка 4"))

    def open_file(self):
        file_types = [
            ("DXF файлы", "*.dxf"),
            ("Все файлы", "*.*")
        ]

        file_path = filedialog.askopenfilename(
            title="Выберите файл",
            filetypes=file_types
        )

        if file_path:
            self.text_widget.insert(tk.END, f"Выбран файл: {file_path}\n")
            # messagebox.showinfo("Файл", f"Файл выбран:\n{file_path}")



            try:
                doc = ezdxf.readfile(file_path)

                def print_entity(e):
                    print("LINE on layer: %s\n" % e.dxf.layer)
                    print("start point: %s\n" % e.dxf.start)
                    print("end point: %s\n" % e.dxf.end)

                msp = doc.modelspace()
                for e in msp:
                    print(e)
                    if e.dxftype() == "POLYLINE":
                        print_entity(e)

            except IOError:
                print(f"Not a DXF file or a generic I/O error.")
            except ezdxf.DXFStructureError:
                print(f"Invalid or corrupted DXF file.")


            # Здесь можно добавить логику для работы с файлом
            # Например, чтение содержимого:
            # try:
            #     with open(file_path, 'r', encoding='utf-8') as file:
            #         content = file.read()
            #         self.text_widget.insert(tk.END, f"Содержимое:\n{content}\n")
            # except Exception as e:
            #     messagebox.showerror("Ошибка", f"Не удалось прочитать файл: {e}")


def main():
    app = MainApplication()
    app.mainloop()


if __name__ == "__main__":
    main()