# -*- coding: utf-8 -*-
__author__ = 'Nikitin'

import sys
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import math

from solid2 import cube, text, cylinder, polygon, set_global_fn

from svg_parser.bs_svg_parser_new import SVGParser
from view_tkinter.widgets.checkbox_frame import CheckboxFrame


class SVGParserApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SVG Parser")
        self.root.geometry("1200x800")

        self.parser = None
        self.setup_ui()

        self.svg_filename = None

    def setup_ui(self):
        # Основной фрейм
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Конфигурация весов
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)

        # Фрейм управления
        control_frame = ttk.Frame(main_frame)
        control_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))

        # Кнопки управления
        ttk.Button(control_frame, text="Выбрать SVG файл",
                   command=self.load_file).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(control_frame, text="Парсить SVG",
                   command=self.parse_svg).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(control_frame, text="Показать график",
                   command=self.show_plot).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(control_frame, text="Создать SCAD",
                   command=self.create_scad).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(control_frame, text="Очистить",
                   command=self.clear_all).pack(side=tk.LEFT)

        # Фрейм для контента
        content_frame = ttk.Frame(main_frame)
        content_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        content_frame.columnconfigure(0, weight=1)
        content_frame.columnconfigure(1, weight=1)
        content_frame.rowconfigure(0, weight=1)

        # Левая панель - текст
        left_frame = ttk.Frame(content_frame)
        left_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        left_frame.columnconfigure(0, weight=1)
        left_frame.rowconfigure(0, weight=1)

        ttk.Label(left_frame, text="HPGL данные:").grid(row=0, column=0, sticky=tk.W)
        self.hpgl_text = scrolledtext.ScrolledText(left_frame, width=50, height=15)
        self.hpgl_text.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # ttk.Label(left_frame, text="Цвета в SVG").grid(row=2, column=0, sticky=tk.W, pady=(10, 0))

        # self.colors = scrolledtext.ScrolledText(left_frame, width=50, height=15)
        self.colors = CheckboxFrame(left_frame,"Цвета в SVG")
        self.colors.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        left_frame.rowconfigure(1, weight=1)
        left_frame.rowconfigure(3, weight=1)

        # Правая панель - график
        right_frame = ttk.Frame(content_frame)
        right_frame.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        right_frame.columnconfigure(0, weight=1)
        right_frame.rowconfigure(1, weight=1)

        ttk.Label(right_frame, text="Визуализация:").grid(row=0, column=0, sticky=tk.W)
        self.plot_frame = ttk.Frame(right_frame, relief=tk.SUNKEN, borderwidth=1)
        self.plot_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Статус бар
        self.status_var = tk.StringVar(value="Готов к работе")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))

    def load_file(self):
        file_path = filedialog.askopenfilename(
            title="Выберите SVG файл",
            filetypes=[("SVG files", "*.svg"), ("All files", "*.*")]
        )
        self.svg_filename = file_path
        self.status_var.set("Файл выбран: " + file_path)

    def parse_svg(self):
        if not self.svg_filename:
            messagebox.showwarning("Предупреждение", "Введите SVG данные для парсинга")
            return

        self.parser = SVGParser(file_path=self.svg_filename)

        print('Parcing done..')

        self.colors.clear()
        svg = self.parser.get_svg()
        # print('Colors=', svg.colors)
        for color in sorted(svg.colors):
            print('Color=', color)
            self.colors.add_checkbox(color)



    def show_plot(self):
        if not self.parser:
            messagebox.showwarning("Предупреждение", "Нет данных для построения графика")
            return

        svg = self.parser.get_svg()
        svg.print_geometry()

        try:
            # Создаем простое отображение с помощью tkinter Canvas
            for widget in self.plot_frame.winfo_children():
                widget.destroy()

            canvas = tk.Canvas(self.plot_frame, bg='white', width=600, height=400)
            canvas.pack(fill=tk.BOTH, expand=True)

            # Получаем диапазон координат
            coord_range = svg.viewbox
            if not coord_range:
                return

            print(coord_range)
            print(svg.dimension)

            # Масштабируем координаты для отображения
            margin = 20
            canvas_width = 600
            canvas_height = 400

            def scale_x(x):
                return margin + (x - coord_range[0]) * (canvas_width - 2 * margin) / coord_range[2]

            def scale_y(y):
                return canvas_height - margin - (y - coord_range[1]) * (canvas_height - 2 * margin) / coord_range[3]

            # Рисуем оси
            canvas.create_line(margin, margin, margin, canvas_height - margin, fill='gray', width=1)
            canvas.create_line(margin, canvas_height - margin, canvas_width - margin, canvas_height - margin,
                               fill='gray', width=1)

            # Рисуем пути

            for path in svg.paths:
                last_x, last_y = None, None
                for point in path:
                    x, y = scale_x(point[0]), scale_y(point[1])

                    if last_x is not None:
                        canvas.create_line(last_x, last_y, x, y, fill='red', width=1)

                    last_x, last_y = x, y

            for polyline in svg.polylines:
                last_x, last_y = None, None
                for point in polyline[0]:
                    x, y = scale_x(point[0]), scale_y(point[1])

                    if last_x is not None:
                        canvas.create_line(last_x, last_y, x, y, fill='red', width=1)

                    last_x, last_y = x, y

            self.status_var.set("График построен")

        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка при построении графика: {str(e)}")

    def create_scad(self):

        if not self.parser:
            messagebox.showwarning("Предупреждение", "Нет данных для построения SCAD")
            return

        print('Create SCAD..')

        svg = self.parser.get_svg()

        # set the number of faces for curved shapes
        set_global_fn(100)

        sx = svg.x_scale
        sy = svg.y_scale

        print('Scale x=', sx, 'Scale y=', sy)
        print('Colors=', svg.colors)

        depth = 1.0
        colors= {
                 '#ffffff',
                 # '#808000',
                 # 'none',
                 # '#000000',
                 # '#c00000',
                 '#000000'
                 }

        model = cylinder(h=1.0, r=1.0)

        for circle in svg.circles:
            if circle.color in colors:
                x, y = circle.center
                r = circle.radius
                model += cylinder(h=depth, r=r * sx).translate(x * sx, y * sy, 0.0)

        # for rect in svg.rects:
        #     x0, y0, x1, y1 = rect
        #     print(x0, y0, x1, y1)
        #     # model += cylinder(h=depth, r=r * sx).translate(x * sx, y * sy, 0.0)
        #
        for path in svg.paths:
            if path.color in colors:
                scaled_path = []
                for x, y in path.path:
                    scaled_path.append((x * sx, y * sy))
                model += polygon(scaled_path).linear_extrude(height=depth)

        for polyline in svg.polylines:
            if polyline.color in colors:
                path = polyline.points
                thickness = polyline.width
                scaled_path = []
                for x, y in path:
                    scaled_path.append((x * sx, y * sy))
                thickness *= sx
                last_point = None
                for point in scaled_path:
                    if last_point:
                        lenght = math.dist(last_point, point)
                        angle = math.degrees(math.atan2(point[1] - last_point[1], point[0] - last_point[0]))
                        line = cube(lenght, thickness, depth).translate((0, -thickness / 2)).rotate(angle).translate(last_point)
                        model += line
                    last_point = point

        model.save_as_scad(filename='svg/1.scad')


    def clear_all(self):
        """Очистка всех данных"""
        self.parser = None
        self.hpgl_text.delete(1.0, tk.END)
        self.colors.delete(1.0, tk.END)

        for widget in self.plot_frame.winfo_children():
            widget.destroy()

        self.status_var.set("Очищено")


def main():
    root = tk.Tk()
    app = SVGParserApp(root)

    if len(sys.argv) > 1:
        app.svg_filename = sys.argv[1]

    root.mainloop()


if __name__ == "__main__":
    main()
