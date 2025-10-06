# -*- coding: utf-8 -*-
__author__ = 'Nikitin'

from bs4 import BeautifulSoup, element
import xml.etree.ElementTree as ET
from typing import List, Dict, Optional, Tuple
import re

class SVGLayout():
    def __init__(self):
        # self.x_scale = 1
        # self.y_scale = 1
        self.dimension=(0,0)
        self.viewbox=(0,0,0,0)
        self.title=''
        self.circles=[]
        self.rects=[]
        self.polylines=[]
        self.paths=[]

    @property
    def x_scale(self)->float:
        return self.dimension[0]/(self.viewbox[2]-self.viewbox[0])

    @property
    def y_scale(self)->float:
        return self.dimension[1]/(self.viewbox[3]-self.viewbox[1])

    def set_viewbox(self,x_0:float, y_0:float,width:float, height:float) -> None:
        self.viewbox=(x_0,y_0,width,height)

    def set_dimension(self, width:float, height:float) -> None:
        self.dimension=(width,height)

    def set_title(self,title:str) -> None:
        self.title = title
        # print('Setting title to '+title)

    def add_circle(self,x:float, y:float, radius:float) -> None:
        self.circles.append((x,y,radius))

    def add_rect(self,x:float, y:float, width:float, height:float) -> None:
        self.rects.append((x,y,width,height))

    def add_polyline(self,points:list[tuple[float, float]], width:float) -> None:
        self.polylines.append((points,width))

    def add_path(self,points:list[tuple[float, float]]) -> None:
        self.paths.append(points)

    def print_geometry(self) -> None:
        print(self.title)

        print('Dimension',self.dimension)
        print('ViewBox', self.viewbox)

        print('Circles')
        for circle in self.circles:
            print(circle)

        print('Rects')
        for rect in self.rects:
            print(rect)

        print('Polylines')
        for polyline in self.polylines:
            print(polyline)

        print('Paths')
        for path in self.paths:
            print(path)

class SVGParser:
    """
    Класс для парсинга SVG файлов с использованием BeautifulSoup
    """

    def __init__(self, svg_content: str = None, file_path: str = None):
        """
        Инициализация парсера

        Args:
            svg_content: SVG содержимое в виде строки
            file_path: путь к SVG файлу
        """
        if file_path:
            with open(file_path, 'r', encoding='utf-8') as f:
                self.svg_content = f.read()
        elif svg_content:
            self.svg_content = svg_content
        else:
            raise ValueError("Необходимо указать svg_content или file_path")

        self.soup = BeautifulSoup(self.svg_content, 'xml')
        if not self.soup.find('svg'):
            raise ValueError("SVG элемент не найден в документе")

        self.svg=SVGLayout()
        self._parse()

    def get_svg(self) ->SVGLayout:
        return self.svg

    def _parse(self)->SVGLayout:
        current_context=dict()
        for root in self.soup.children:
            if isinstance(root, element.Tag):
                print(type(root))
                if root.name == 'svg':
                    viewBox=root.attrs.get('viewBox').split(' ')
                    self.svg.set_viewbox(float(viewBox[0]),float(viewBox[1]),float(viewBox[2]),float(viewBox[3]))

                    self.svg.set_dimension(float(root.attrs.get('width').rstrip('m')) , float(root.attrs.get('height').rstrip('m')))

                    print(root.name)
                    print(root.attrs)
                    print('+++++++++++++++++++++++++++++++++++++++++++++++++++')
                for tag in root.contents:
                    if isinstance(tag, element.Tag):
                        if tag.name == 'title':
                            self.svg.set_title(tag.string)
                        elif tag.name == 'g':
                            self.parse_group(tag, current_context)
                        else:
                            self.parse_shape(tag, current_context)

        return self.svg


    # Recursively parse the tag <G
    def parse_group(self, tag_g: element.Tag, current_context:dict) -> None:
        print('  Parsing G-tag', tag_g.attrs)
        print('    IN CONTEXT:', current_context)
        context=current_context.copy()
        # print('    Proceed attrs', tag_g.attrs)
        for attr,value in tag_g.attrs.items():
            # print(attr, value)
            context[attr]=value
        # print('CONTEXT:',context)

        for tag in tag_g.contents:
            if isinstance(tag, element.Tag):
                if tag.name == 'g':
                    self.parse_group(tag, context)

                else:
                    self.parse_shape(tag, context)

    def parse_shape(self, tag: element.Tag, current_context:dict) -> None:
        print('  Parsing tag',tag.name, tag.attrs)
        print('    IN CONTEXT:', current_context)

        if tag.name == 'path':
            points = tag.attrs['d']
            path = []
            for point in points.split(' '):
                # print(point)
                if point:
                    # print(point)
                    if point.startswith('Z'):
                        path.append(path[0])
                        break
                    pair = point.strip('ML').split(',')
                    path.append((float(pair[0]), float(pair[1])))
                    # print(point.split(','))
            self.svg.add_path(path)

        elif tag.name == 'rect':
            self.svg.add_rect(float(tag.attrs['x']), float(tag.attrs['y']), float(tag.attrs['width']),
                              float(tag.attrs['height']))

        elif tag.name == 'polyline':
            points = tag.attrs['points']
            path = []
            for point in points.split(' '):
                if point:
                    pair = point.split(',')
                    path.append((float(pair[0]), float(pair[1])))
                    # print(point.split(','))
            self.svg.add_polyline(path, float(current_context['stroke-width']))

        elif tag.name == 'circle':
            self.svg.add_circle(float(tag.attrs['cx']), float(tag.attrs['cy']), float(tag.attrs['r']))

        else:
            print('Unknown tag: ', tag.name)
            print(' string: "', tag.string, '"')

        print()

    def get_svg_dimensions(self) -> Dict[str, float]:
        """
        Получить размеры SVG

        Returns:
            Словарь с шириной, высотой и viewBox
        """
        dimensions = {}

        # Получаем ширину и высоту
        width = self.svg_element.get('width')
        height = self.svg_element.get('height')
        viewbox = self.svg_element.get('viewBox')

        # Парсим числовые значения (убираем 'px', 'pt' и т.д.)
        if width:
            dimensions['width'] = self._parse_unit(width)
        if height:
            dimensions['height'] = self._parse_unit(height)
        if viewbox:
            dimensions['viewBox'] = [float(x) for x in viewbox.split()]

        return dimensions


    #
    # def get_all_paths(self) -> List[Dict]:
    #     """
    #     Получить все path элементы
    #
    #     Returns:
    #         Список словарей с информацией о path
    #     """
    #     paths = []
    #     for path in self.svg_element.find_all('path'):
    #         path_info = {
    #             'element': path,
    #             'd': path.get('d', ''),
    #             'id': path.get('id'),
    #             'class': path.get('class'),
    #             'style': self._parse_style(path.get('style', '')),
    #             'fill': path.get('fill'),
    #             'stroke': path.get('stroke'),
    #             'stroke_width': path.get('stroke-width')
    #         }
    #         paths.append(path_info)
    #
    #     return paths
    #
    # def get_all_shapes(self) -> Dict[str, List[Dict]]:
    #     """
    #     Получить все геометрические фигуры
    #
    #     Returns:
    #         Словарь с различными типами фигур
    #     """
    #     shapes = {
    #         'rects': [],
    #         'circles': [],
    #         'ellipses': [],
    #         'lines': [],
    #         'polygons': [],
    #         'polylines': []
    #     }
    #
    #     # Прямоугольники
    #     for rect in self.svg_element.find_all('rect'):
    #         shapes['rects'].append({
    #             'element': rect,
    #             'x': self._parse_unit(rect.get('x', '0')),
    #             'y': self._parse_unit(rect.get('y', '0')),
    #             'width': self._parse_unit(rect.get('width', '0')),
    #             'height': self._parse_unit(rect.get('height', '0')),
    #             'id': rect.get('id'),
    #             'class': rect.get('class')
    #         })
    #
    #     # Круги
    #     for circle in self.svg_element.find_all('circle'):
    #         shapes['circles'].append({
    #             'element': circle,
    #             'cx': self._parse_unit(circle.get('cx', '0')),
    #             'cy': self._parse_unit(circle.get('cy', '0')),
    #             'r': self._parse_unit(circle.get('r', '0')),
    #             'id': circle.get('id'),
    #             'class': circle.get('class')
    #         })
    #
    #     # Эллипсы
    #     for ellipse in self.svg_element.find_all('ellipse'):
    #         shapes['ellipses'].append({
    #             'element': ellipse,
    #             'cx': self._parse_unit(ellipse.get('cx', '0')),
    #             'cy': self._parse_unit(ellipse.get('cy', '0')),
    #             'rx': self._parse_unit(ellipse.get('rx', '0')),
    #             'ry': self._parse_unit(ellipse.get('ry', '0')),
    #             'id': ellipse.get('id'),
    #             'class': ellipse.get('class')
    #         })
    #
    #     # Линии
    #     for line in self.svg_element.find_all('line'):
    #         shapes['lines'].append({
    #             'element': line,
    #             'x1': self._parse_unit(line.get('x1', '0')),
    #             'y1': self._parse_unit(line.get('y1', '0')),
    #             'x2': self._parse_unit(line.get('x2', '0')),
    #             'y2': self._parse_unit(line.get('y2', '0')),
    #             'id': line.get('id'),
    #             'class': line.get('class')
    #         })
    #
    #     # Многоугольники
    #     for poly in self.svg_element.find_all('polygon'):
    #         points = self._parse_points(poly.get('points', ''))
    #         shapes['polygons'].append({
    #             'element': poly,
    #             'points': points,
    #             'id': poly.get('id'),
    #             'class': poly.get('class')
    #         })
    #
    #     # Ломаные линии
    #     for poly in self.svg_element.find_all('polyline'):
    #         points = self._parse_points(poly.get('points', ''))
    #         shapes['polylines'].append({
    #             'element': poly,
    #             'points': points,
    #             'id': poly.get('id'),
    #             'class': poly.get('class')
    #         })
    #
    #     return shapes
    #
    # def get_text_elements(self) -> List[Dict]:
    #     """
    #     Получить все текстовые элементы
    #
    #     Returns:
    #         Список текстовых элементов
    #     """
    #     texts = []
    #     for text in self.svg_element.find_all('text'):
    #         text_info = {
    #             'element': text,
    #             'content': text.get_text(strip=True),
    #             'x': self._parse_unit(text.get('x', '0')),
    #             'y': self._parse_unit(text.get('y', '0')),
    #             'id': text.get('id'),
    #             'class': text.get('class'),
    #             'font_family': text.get('font-family'),
    #             'font_size': text.get('font-size')
    #         }
    #         texts.append(text_info)
    #
    #     return texts
    #
    # def get_groups(self) -> List[Dict]:
    #     """
    #     Получить все группы (g элементы)
    #
    #     Returns:
    #         Список групп с их содержимым
    #     """
    #     groups = []
    #     for group in self.svg_element.find_all('g'):
    #         group_info = {
    #             'element': group,
    #             'id': group.get('id'),
    #             'class': group.get('class'),
    #             'transform': group.get('transform'),
    #             'children_count': len(group.find_all(recursive=False))
    #         }
    #         groups.append(group_info)
    #
    #     return groups
    #
    # def find_elements_by_class(self, class_name: str) -> List[Dict]:
    #     """
    #     Найти элементы по классу
    #
    #     Args:
    #         class_name: имя класса для поиска
    #
    #     Returns:
    #         Список найденных элементов
    #     """
    #     elements = []
    #     for element in self.svg_element.find_all(class_=class_name):
    #         elem_info = {
    #             'element': element,
    #             'tag': element.name,
    #             'id': element.get('id'),
    #             'class': element.get('class')
    #         }
    #         elements.append(elem_info)
    #
    #     return elements
    #
    # def get_element_by_id(self, element_id: str) -> Optional[Dict]:
    #     """
    #     Найти элемент по ID
    #
    #     Args:
    #         element_id: ID элемента
    #
    #     Returns:
    #         Информация об элементе или None
    #     """
    #     element = self.svg_element.find(id=element_id)
    #     if element:
    #         return {
    #             'element': element,
    #             'tag': element.name,
    #             'id': element.get('id'),
    #             'class': element.get('class')
    #         }
    #     return None
    #
    # def get_style_info(self) -> Dict:
    #     """
    #     Получить информацию о стилях
    #
    #     Returns:
    #         Словарь с информацией о стилях
    #     """
    #     styles = {}
    #
    #     # Внутренние стили
    #     style_elements = self.svg_element.find_all('style')
    #     for style_elem in style_elements:
    #         styles['internal'] = style_elem.get_text()
    #
    #     # Внешние стили
    #     links = self.svg_element.find_all('link', rel='stylesheet')
    #     if links:
    #         styles['external'] = [link.get('href') for link in links]
    #
    #     return styles
    #
    # def count_elements(self) -> Dict[str, int]:
    #     """
    #     Подсчитать количество элементов по типам
    #
    #     Returns:
    #         Словарь с количеством элементов каждого типа
    #     """
    #     tags = ['path', 'rect', 'circle', 'ellipse', 'line',
    #             'polygon', 'polyline', 'text', 'g', 'use']
    #
    #     counts = {}
    #     for tag in tags:
    #         counts[tag] = len(self.svg_element.find_all(tag))
    #
    #     return counts

    def _parse_unit(self, value: str) -> float:
        """
        Парсить числовые значения с единицами измерения

        Args:
            value: строковое значение с единицами

        Returns:
            Числовое значение
        """
        if not value:
            return 0.0

        # Убираем единицы измерения (px, pt, em, etc.)
        numeric_value = re.sub(r'[^\d.-]', '', value)
        return float(numeric_value) if numeric_value else 0.0


    #
    # def _parse_style(self, style_string: str) -> Dict[str, str]:
    #     """
    #     Парсить строку стиля в словарь
    #
    #     Args:
    #         style_string: строка стиля
    #
    #     Returns:
    #         Словарь свойств стиля
    #     """
    #     if not style_string:
    #         return {}
    #
    #     styles = {}
    #     for style in style_string.split(';'):
    #         if ':' in style:
    #             key, value = style.split(':', 1)
    #             styles[key.strip()] = value.strip()
    #
    #     return styles
    #
    # def _parse_points(self, points_string: str) -> List[Tuple[float, float]]:
    #     """
    #     Парсить строку points для polygon/polyline
    #
    #     Args:
    #         points_string: строка с точками
    #
    #     Returns:
    #         Список кортежей (x, y)
    #     """
    #     if not points_string:
    #         return []
    #
    #     points = []
    #     coords = re.findall(r'[-+]?\d*\.?\d+', points_string)
    #
    #     for i in range(0, len(coords), 2):
    #         if i + 1 < len(coords):
    #             x = float(coords[i])
    #             y = float(coords[i + 1])
    #             points.append((x, y))
    #
    #     return points
    #
    # def get_svg_string(self) -> str:
    #     """
    #     Получить исходную SVG строку
    #
    #     Returns:
    #         SVG содержимое как строка
    #     """
    #     return str(self.svg_element.prettify())
    #
    # def save_modified_svg(self, file_path: str):
    #     """
    #     Сохранить модифицированный SVG
    #
    #     Args:
    #         file_path: путь для сохранения
    #     """
    #     with open(file_path, 'w', encoding='utf-8') as f:
    #         f.write(str(self.svg_element.prettify()))


# Пример использования
if __name__ == "__main__":
    # Пример SVG содержимого
    sample_svg = '''
    <svg width="100" height="100" xmlns="http://www.w3.org/2000/svg">
        <rect x="10" y="10" width="80" height="80" fill="red" class="shape"/>
        <circle cx="50" cy="50" r="30" fill="blue" id="circle1"/>
        <path d="M10,10 L50,50 L90,10 Z" fill="green" class="shape"/>
        <text x="20" y="90" font-family="Arial" font-size="12">Hello SVG!</text>
        <g id="group1" class="container">
            <line x1="10" y1="20" x2="90" y2="20" stroke="black"/>
        </g>
    </svg>
    '''
    # Создаем парсер
    parser = SVGParser(svg_content=sample_svg)
    parser.get_svg().print_geometry()
