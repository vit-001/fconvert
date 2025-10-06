# -*- coding: utf-8 -*-
__author__ = 'Nikitin'

import sys
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import re
import math
from collections import defaultdict

import numpy as np
from svgpathtools import svg2paths, svg2paths2
import trimesh
import trimesh.path.polygons

from solid2 import cube, text, cylinder, polygon, set_global_fn

from svg_parser.bs_svg_parser import SVGParser


#
# class ProteusSvgParser:
#     def __init__(self):
#         self.parser = None
#
#         # self.commands = []
#         self.paths = []
#         # self.current_position = (0, 0)
#         # self.pen_state = 0  # 0 - up, 1 - down
#
#     def parse(self, svg_file):
#
#         try:
#
#             self.parser = SVGParser(file_path=svg_file)
#             self.parser.svg.print_geometry()
#
#             # Чтение SVG
#             paths, attributes, svg_attributes = svg2paths2(svg_file)
#             # paths, attributes = svg2paths(svg_file)
#
#             # for path in paths:
#             #     print(path)
#
#             # print(attributes)
#             # for attribute in attributes:
#             #     print(attribute)
#
#             # print('==============')
#             # print(svg_attributes)
#             #
#             # for attribute in svg_attributes:
#             #     print(attribute, svg_attributes[attribute])
#
#             if not paths:
#                 print("Не найдено путей в SVG файле")
#                 return False
#
#             all_meshes = []
#
#             for path, attr in zip(paths,attributes):
#                 # print(path)
#                 # print(attr)
#                 # Дискретизация пути
#                 points = []
#                 for segment in path:
#                     # print(segment)
#                     for t in np.linspace(0, 1, 10):
#                         point = segment.point(t)
#                         # print(point)
#                         points.append([point.real, point.imag])
#
#                 if len(points) < 3:
#                     continue
#
#                 # Создание 2D полигона
#                 # polygon = trimesh.path.polygons.paths_to_polygons(points)
#
#
#                 # print(points[0], points[-1], points[0][0]-points[-1][0],points[0][1]- points[-1][1])
#
#                 self.paths.append(points)
#
#             # Экструзия в 3D
#             # mesh_3d = polygon.extrude(extrusion_height)
#
#             # if mesh_3d is not None:
#             #     all_meshes.append(mesh_3d)
#
#             # if not all_meshes:
#             #     print("Не удалось создать 3D меши")
#             #     return False
#             #
#             # # Объединение всех мешей
#             # combined_mesh = trimesh.util.concatenate(all_meshes)
#
#             # Экспорт в STL
#             # combined_mesh.export(stl_file)
#             # print(f"Файл успешно сконвертирован: {stl_file}")
#
#             # print(self.paths)
#             # print(len(self.paths))
#
#             return self.paths
#
#         except Exception as e:
#             print(f"Ошибка при конвертации: {str(e)}")
#             return False
#
#     # def clean_hpgl(self, hpgl_string):
#     #     """Очистка HPGL строки от комментариев и лишних символов"""
#     #     # Удаляем комментарии (все что между ; и следующим ;)
#     #     cleaned = re.sub(r';.*?;', ';', hpgl_string)
#     #     # Удаляем одиночные комментарии в конце
#     #     cleaned = re.sub(r';[^;]*$', '', cleaned)
#     #     # Заменяем переносы строк и табы на пробелы
#     #     cleaned = re.sub(r'[\n\r\t]+', ' ', cleaned)
#     #     # Удаляем лишние пробелы
#     #     cleaned = re.sub(r'\s+', ' ', cleaned)
#     #     return cleaned.strip()
#
#     # def parse_command(self, cmd_str):
#     #     """Парсинг отдельной команды"""
#     #     if len(cmd_str) < 2:
#     #         return None
#     #
#     #     command_code = cmd_str[:2]
#     #     parameters_str = cmd_str[2:].strip()
#     #
#     #     # Парсим параметры
#     #     parameters = []
#     #     if parameters_str:
#     #         # Разбиваем по запятым, но учитываем отрицательные числа
#     #         param_list = re.findall(r'-?\d+\.?\d*', parameters_str)
#     #         parameters = [self.parse_parameter(p) for p in param_list]
#     #
#     #     return {
#     #         'code': command_code,
#     #         'parameters': parameters,
#     #         'raw': cmd_str
#     #     }
#
#     # def parse_parameter(self, param_str):
#     #     """Парсинг параметра в число"""
#     #     try:
#     #         if '.' in param_str:
#     #             return float(param_str)
#     #         else:
#     #             return int(param_str)
#     #     except ValueError:
#     #         return param_str
#
#     # def execute_command(self, command):
#     #     """Выполнение команды и сбор точек"""
#     #     code = command['code']
#     #     params = command['parameters']
#     #
#     #     if code == 'IN':  # Initialize
#     #         self.current_position = (0, 0)
#     #         self.pen_state = 0
#     #
#     #     elif code == 'PU':  # Pen Up
#     #         self.pen_state = 0
#     #         if len(params) >= 2:
#     #             for i in range(0, len(params), 2):
#     #                 if i + 1 < len(params):
#     #                     x, y = params[i], params[i + 1]
#     #                     self.current_position = (x, y)
#     #                     self.points.append({
#     #                         'x': x, 'y': y, 'pen': 0, 'command': 'PU'
#     #                     })
#     #
#     #     elif code == 'PD':  # Pen Down
#     #         self.pen_state = 1
#     #         if len(params) >= 2:
#     #             for i in range(0, len(params), 2):
#     #                 if i + 1 < len(params):
#     #                     x, y = params[i], params[i + 1]
#     #                     self.current_position = (x, y)
#     #                     self.points.append({
#     #                         'x': x, 'y': y, 'pen': 1, 'command': 'PD'
#     #                     })
#     #
#     #     elif code == 'PA':  # Plot Absolute
#     #         if len(params) >= 2:
#     #             for i in range(0, len(params), 2):
#     #                 if i + 1 < len(params):
#     #                     x, y = params[i], params[i + 1]
#     #                     self.current_position = (x, y)
#     #                     self.points.append({
#     #                         'x': x, 'y': y, 'pen': self.pen_state, 'command': 'PA'
#     #                     })
#     #
#     #     elif code == 'PR':  # Plot Relative
#     #         if len(params) >= 2:
#     #             for i in range(0, len(params), 2):
#     #                 if i + 1 < len(params):
#     #                     dx, dy = params[i], params[i + 1]
#     #                     x = self.current_position[0] + dx
#     #                     y = self.current_position[1] + dy
#     #                     self.current_position = (x, y)
#     #                     self.points.append({
#     #                         'x': x, 'y': y, 'pen': self.pen_state, 'command': 'PR'
#     #                     })
#     #
#     #     elif code == 'CI':  # Circle
#     #         if params:
#     #             radius = params[0]
#     #             # Генерируем точки для круга
#     #             circle_points = self.generate_circle_points(
#     #                 self.current_position[0], self.current_position[1], radius
#     #             )
#     #             for x, y in circle_points:
#     #                 self.points.append({
#     #                     'x': x, 'y': y, 'pen': 1, 'command': 'CI'
#     #                 })
#     #
#     #     elif code == 'AA':  # Arc Absolute
#     #         if len(params) >= 3:
#     #             x, y, angle = params[0], params[1], params[2]
#     #             # Упрощенная реализация дуги
#     #             self.points.append({
#     #                 'x': x, 'y': y, 'pen': 1, 'command': 'AA'
#     #             })
#     #
#     #     elif code == 'AR':  # Arc Relative
#     #         if len(params) >= 3:
#     #             dx, dy, angle = params[0], params[1], params[2]
#     #             x = self.current_position[0] + dx
#     #             y = self.current_position[1] + dy
#     #             self.points.append({
#     #                 'x': x, 'y': y, 'pen': 1, 'command': 'AR'
#     #             })
#     #
#     # def generate_circle_points(self, cx, cy, radius, num_points=36):
#     #     """Генерация точек для круга"""
#     #     points = []
#     #     for i in range(num_points + 1):
#     #         angle = 2 * math.pi * i / num_points
#     #         x = cx + radius * math.cos(angle)
#     #         y = cy + radius * math.sin(angle)
#     #         points.append((x, y))
#     #     return points
#
#     # def get_statistics(self):
#     #     """Получение статистики по командам"""
#     #     stats = defaultdict(int)
#     #     for cmd in self.commands:
#     #         stats[cmd['code']] += 1
#     #
#     #     return dict(stats)
#     #
#     # def get_coordinate_range(self):
#     #     """Получение диапазона координат"""
#     #     if not self.paths:
#     #         return None
#     #
#     #     x_min = 0.0
#     #     x_max = 0.0
#     #     y_min = 0.0
#     #     y_max = 0.0
#     #
#     #
#     #     for path in self.paths:
#     #         x_coords = [p[0] for p in path]
#     #         y_coords = [p[1] for p in path]
#     #
#     #         x_min = min(x_min, min(x_coords))
#     #         x_max = max(x_max, max(x_coords))
#     #         y_min = min(y_min, min(y_coords))
#     #         y_max = max(y_max, max(y_coords))
#     #
#     #
#     #     return {
#     #         'x_min': x_min,
#     #         'x_max': x_max,
#     #         'y_min': y_min,
#     #         'y_max': y_max,
#     #         'width': x_max - x_min,
#     #         'height': y_max - y_min
#     #     }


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

        ttk.Label(left_frame, text="Результаты парсинга:").grid(row=2, column=0, sticky=tk.W, pady=(10, 0))
        self.result_text = scrolledtext.ScrolledText(left_frame, width=50, height=15)
        self.result_text.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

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
        """Загрузка HPGL файла"""
        file_path = filedialog.askopenfilename(
            title="Выберите SVG файл",
            filetypes=[("SVG files", "*.svg"), ("All files", "*.*")]
        )
        self.svg_filename = file_path
        self.status_var.set("Файл выбран: " + file_path)

    def parse_svg(self):
        # """Парсинг HPGL данных"""
        # hpgl_data = self.hpgl_text.get(1.0, tk.END).strip()
        if not self.svg_filename:
            messagebox.showwarning("Предупреждение", "Введите SVG данные для парсинга")
            return

        # try:
        self.parser = SVGParser(file_path=self.svg_filename)

        # self.parser.get_svg().print_geometry()

        print('Parcing done..')

        # Вывод результатов
        # self.result_text.delete(1.0, tk.END)
        # self.result_text.insert(tk.END, "=== РЕЗУЛЬТАТЫ ПАРСИНГА ===\n\n")
        # self.result_text.insert(tk.END, f"Обработано команд: {len(commands)}\n")
        # self.result_text.insert(tk.END, f"Сгенерировано точек: {len(self.parser.points)}\n\n")

        # Статистика команд
        # stats = self.parser.get_statistics()
        # self.result_text.insert(tk.END, "СТАТИСТИКА КОМАНД:\n")
        # for cmd, count in sorted(stats.items()):
        #     self.result_text.insert(tk.END, f"  {cmd}: {count}\n")

        # Диапазон координат
        # coord_range = self.parser.get_coordinate_range()
        # if coord_range:
        #     self.result_text.insert(tk.END, f"\nДИАПАЗОН КООРДИНАТ:\n")
        #     self.result_text.insert(tk.END, f"  X: {coord_range['x_min']:.1f} - {coord_range['x_max']:.1f}\n")
        #     self.result_text.insert(tk.END, f"  Y: {coord_range['y_min']:.1f} - {coord_range['y_max']:.1f}\n")
        #     self.result_text.insert(tk.END, f"  Размер: {coord_range['width']:.1f} x {coord_range['height']:.1f}\n")

        # Детали команд
        # self.result_text.insert(tk.END, f"\nДЕТАЛИ КОМАНД (первые 30):\n")
        # for i, cmd in enumerate(commands[:30]):
        #     params_str = ", ".join(str(p) for p in cmd['parameters'])
        #     self.result_text.insert(tk.END, f"{i + 1:3d}. {cmd['code']} {params_str}\n")

        # if len(commands) > 30:
        #     self.result_text.insert(tk.END, f"... и еще {len(commands) - 30} команд\n")
        #
        # self.status_var.set(f"Парсинг завершен. Команд: {len(commands)}, Точек: {len(self.parser.points)}")

        # except Exception as e:
        #     messagebox.showerror("Ошибка", f"Ошибка при парсинге SVG: {str(e)}")

    def show_plot(self):
        """Отображение графика"""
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

        # Создаем окно анализа
        # analysis_window = tk.Toplevel(self.root)
        # analysis_window.title("Детальный анализ HPGL")
        # analysis_window.geometry("600x400")
        #
        # text_area = scrolledtext.ScrolledText(analysis_window, wrap=tk.WORD)
        # text_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        #
        # # Генерируем отчет
        # report = self.generate_analysis_report()
        # text_area.insert(tk.END, report)
        # text_area.config(state=tk.DISABLED)

        svg = self.parser.get_svg()

        # set the number of faces for curved shapes
        set_global_fn(100)

        sx = svg.x_scale
        sy = svg.y_scale

        print('Scale x=', sx, 'Scale y=', sy)

        depth = 1.0

        model = cylinder(h=1.0, r=1.0)

        for circle in svg.circles:
            x, y, r = circle
            model += cylinder(h=depth, r=r * sx).translate(x * sx, y * sy, 0.0)

        for rect in svg.rects:
            x0, y0, x1, y1 = rect
            print(x0, y0, x1, y1)
            # model += cylinder(h=depth, r=r * sx).translate(x * sx, y * sy, 0.0)

        for path in svg.paths:
            scaled_path = []
            for x, y in path:
                scaled_path.append((x * sx, y * sy))
            model += polygon(scaled_path).linear_extrude(height=depth)

        for polyline in svg.polylines:
            path, thickness = polyline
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

    # def generate_analysis_report(self):
    #     """Генерация отчета анализа"""
    #     report = "=== ДЕТАЛЬНЫЙ АНАЛИЗ HPGL ===\n\n"
    #
    #     # Статистика команд
    #     stats = self.parser.get_statistics()
    #     report += "СТАТИСТИКА КОМАНД:\n"
    #     total_commands = len(self.parser.commands)
    #     for cmd, count in sorted(stats.items()):
    #         percentage = (count / total_commands) * 100
    #         report += f"  {cmd}: {count} ({percentage:.1f}%)\n"
    #
    #     report += f"\nВсего команд: {total_commands}\n\n"
    #
    #     # Анализ точек
    #     pen_down_points = [p for p in self.parser.points if p['pen'] == 1]
    #     pen_up_points = [p for p in self.parser.points if p['pen'] == 0]
    #
    #     report += "АНАЛИЗ ТОЧЕК:\n"
    #     report += f"  Всего точек: {len(self.parser.points)}\n"
    #     report += f"  Точек рисования: {len(pen_down_points)}\n"
    #     report += f"  Точек перемещения: {len(pen_up_points)}\n"
    #
    #     # Диапазон координат
    #     coord_range = self.parser.get_coordinate_range()
    #     if coord_range:
    #         report += f"\nДИАПАЗОН КООРДИНАТ:\n"
    #         report += f"  X: {coord_range['x_min']:.1f} - {coord_range['x_max']:.1f}\n"
    #         report += f"  Y: {coord_range['y_min']:.1f} - {coord_range['y_max']:.1f}\n"
    #         report += f"  Ширина: {coord_range['width']:.1f}\n"
    #         report += f"  Высота: {coord_range['height']:.1f}\n"
    #         report += f"  Центр: ({coord_range['x_min'] + coord_range['width'] / 2:.1f}, "
    #         report += f"{coord_range['y_min'] + coord_range['height'] / 2:.1f})\n"
    #
    #     return report

    def clear_all(self):
        """Очистка всех данных"""
        self.parser = None
        self.hpgl_text.delete(1.0, tk.END)
        self.result_text.delete(1.0, tk.END)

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
