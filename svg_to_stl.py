import numpy as np
import xml.etree.ElementTree as ET
from stl import mesh
import matplotlib.path as mpath
import matplotlib.patches as patches
import matplotlib.pyplot as plt
from scipy.spatial import Delaunay
import tempfile
import os


class SVGtoSTLConverter:
    def __init__(self, extrusion_height=1.0, resolution=100):
        """
        Инициализация конвертера

        Args:
            extrusion_height (float): Высота экструзии для 3D модели
            resolution (int): Разрешение для дискретизации кривых
        """
        self.extrusion_height = extrusion_height
        self.resolution = resolution

    def parse_svg_path(self, path_data):
        """Парсинг данных пути SVG"""
        # Простая реализация - в реальном приложении нужно использовать
        # специализированные библиотеки для парсинга SVG path
        path = mpath.Path()

        # Базовая реализация для простых путей
        # В реальном приложении используйте svg.path или аналогичные библиотеки
        commands = path_data.replace(',', ' ').split()
        i = 0
        vertices = []

        while i < len(commands):
            cmd = commands[i]
            if cmd in ['M', 'm']:  # Move to
                x = float(commands[i + 1])
                y = float(commands[i + 2])
                vertices.append([x, y])
                i += 3
            elif cmd in ['L', 'l']:  # Line to
                x = float(commands[i + 1])
                y = float(commands[i + 2])
                vertices.append([x, y])
                i += 3
            else:
                i += 1

        return np.array(vertices) if vertices else np.array([])

    def triangulate_polygon(self, vertices):
        """Триангуляция полигона"""
        if len(vertices) < 3:
            return np.array([])

        # Используем Delaunay триангуляцию
        try:
            tri = Delaunay(vertices)
            return vertices[tri.simplices]
        except:
            # Простая триангуляция для выпуклых полигонов
            triangles = []
            for i in range(1, len(vertices) - 1):
                triangles.append([vertices[0], vertices[i], vertices[i + 1]])
            return np.array(triangles)

    def create_3d_mesh_from_2d(self, vertices_2d):
        """Создание 3D меша из 2D вершин"""
        if len(vertices_2d) == 0:
            return None

        # Создаем верхнюю и нижнюю поверхности
        vertices_3d = []
        faces = []

        # Добавляем нижние вершины
        bottom_vertices = np.column_stack([vertices_2d, np.zeros(len(vertices_2d))])
        vertices_3d.extend(bottom_vertices)

        # Добавляем верхние вершины
        top_vertices = np.column_stack([vertices_2d, np.full(len(vertices_2d), self.extrusion_height)])
        vertices_3d.extend(top_vertices)

        vertices_3d = np.array(vertices_3d)
        n = len(vertices_2d)

        # Триангуляция нижней поверхности
        bottom_triangles = self.triangulate_polygon(vertices_2d)
        for tri in bottom_triangles:
            indices = [np.where((vertices_3d == np.append(v, 0)).all(axis=1))[0][0] for v in tri]
            faces.append(indices)

        # Триангуляция верхней поверхности
        for tri in bottom_triangles:
            indices = [np.where((vertices_3d == np.append(v, self.extrusion_height)).all(axis=1))[0][0] for v in tri]
            faces.append(indices[::-1])  # Обратный порядок для правильной нормали

        # Боковые грани
        for i in range(n):
            j = (i + 1) % n
            faces.append([i, j, j + n])
            faces.append([i, j + n, i + n])

        return vertices_3d, np.array(faces)

    def convert_svg_to_stl(self, svg_file, stl_file):
        """
        Основная функция конвертации

        Args:
            svg_file (str): Путь к SVG файлу
            stl_file (str): Путь для сохранения STL файла
        """
        try:
            # Парсинг SVG
            tree = ET.parse(svg_file)
            root = tree.getroot()

            all_vertices = []

            # Поиск всех path элементов
            for elem in root.iter():
                if 'path' in elem.tag:
                    path_data = elem.get('d', '')
                    if path_data:
                        vertices = self.parse_svg_path(path_data)
                        if len(vertices) > 0:
                            all_vertices.append(vertices)

                # Также можно добавить обработку других элементов (rect, circle, etc.)
                elif 'rect' in elem.tag:
                    x = float(elem.get('x', 0))
                    y = float(elem.get('y', 0))
                    width = float(elem.get('width', 0))
                    height = float(elem.get('height', 0))

                    vertices = np.array([
                        [x, y],
                        [x + width, y],
                        [x + width, y + height],
                        [x, y + height]
                    ])
                    all_vertices.append(vertices)

            if not all_vertices:
                print("Не найдено подходящих элементов в SVG файле")
                return False

            # Создание 3D меша
            all_faces = []
            all_vertices_3d = []
            vertex_offset = 0

            for vertices_2d in all_vertices:
                if len(vertices_2d) >= 3:
                    vertices_3d, faces = self.create_3d_mesh_from_2d(vertices_2d)
                    if vertices_3d is not None:
                        # Смещаем индексы вершин для объединенного меша
                        faces += vertex_offset
                        all_faces.extend(faces)
                        all_vertices_3d.extend(vertices_3d)
                        vertex_offset += len(vertices_3d)

            if not all_faces:
                print("Не удалось создать 3D геометрию")
                return False

            # Создание STL меша
            stl_mesh = mesh.Mesh(np.zeros(len(all_faces), dtype=mesh.Mesh.dtype))

            for i, face in enumerate(all_faces):
                for j in range(3):
                    stl_mesh.vectors[i][j] = all_vertices_3d[face[j]]

            # Сохранение STL файла
            stl_mesh.save(stl_file)
            print(f"Файл успешно сконвертирован: {stl_file}")
            return True

        except Exception as e:
            print(f"Ошибка при конвертации: {str(e)}")
            return False


# Альтернативная версия с использованием библиотеки svgpathtools
def convert_svg_to_stl_advanced(svg_file, stl_file, extrusion_height=1.0):
    """
    Более продвинутая версия с использованием svgpathtools
    Требует установки: pip install svgpathtools numpy-stl
    """
    try:
        from svgpathtools import svg2paths
        import trimesh

        # Чтение SVG
        paths, attributes = svg2paths(svg_file)

        # print(attributes)

        with open(svg_file, 'b') as f:
            load=trimesh.path.exchange.svg_io.svg_to_path(f)
            print(load)

        # if not paths:
        #     print("Не найдено путей в SVG файле")
        #     return False

        all_meshes = []

        # for path in paths:
        #     # print(path)
        #     # Дискретизация пути
        #     points = []
        #     for segment in path:
        #         for t in np.linspace(0, 1, 50):
        #             point = segment.point(t)
        #             points.append([point.real, point.imag])
        #
        #     if len(points) < 3:
        #         continue

            # Создание 2D полигона
            # polygon = trimesh.path.polygon.Polygon(points)

            # Экструзия в 3D
            # mesh_3d = polygon.extrude(extrusion_height)

            # if mesh_3d is not None:
            #     all_meshes.append(mesh_3d)

        # if not all_meshes:
        #     print("Не удалось создать 3D меши")
        #     return False
        #
        # # Объединение всех мешей
        # combined_mesh = trimesh.util.concatenate(all_meshes)

        # Экспорт в STL
        # combined_mesh.export(stl_file)
        print(f"Файл успешно сконвертирован: {stl_file}")
        return True

    except ImportError as e:
        # print("Для использования этой функции установите: pip install ",)
        print(e)
        return False
    except Exception as e:
        print(f"Ошибка при конвертации: {str(e)}")
        return False


# Пример использования
if __name__ == "__main__":
    # Конвертация простым методом
    # converter = SVGtoSTLConverter(extrusion_height=2.0)
    # converter.convert_svg_to_stl("dxf/1.svg", "dxf/1simple.stl")

    # Конвертация продвинутым методом (если установлены библиотеки)
    convert_svg_to_stl_advanced("svg/1.svg", "svg/1prop.stl", extrusion_height=2.0)

    print("Конвертация завершена!")