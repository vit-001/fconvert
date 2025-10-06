# -*- coding: utf-8 -*-
__author__ = 'Nikitin'

from bs4 import BeautifulSoup, element
from svg_parser.pcb_layout import PcbLayout, Circle, Rect, Polyline, Path

class SVGParser:
    def __init__(self, svg_content: str = None, file_path: str = None):
        if file_path:
            with open(file_path, 'r', encoding='utf-8') as f:
                svg_content = f.read()
        elif svg_content is None:
            raise ValueError("Необходимо указать svg_content или file_path")

        soup = BeautifulSoup(svg_content, 'xml')
        if not soup.find('svg'):
            raise ValueError("SVG элемент не найден в документе")

        self.svg = PcbLayout()
        self._parse(soup)

    def _parse(self, soup: BeautifulSoup):
        current_context = dict()
        for root in soup.children:
            if isinstance(root, element.Tag):
                # print(type(root))
                if root.name == 'svg':
                    viewBox = root.attrs.get('viewBox').split(' ')
                    self.svg.set_viewbox(float(viewBox[0]), float(viewBox[1]), float(viewBox[2]), float(viewBox[3]))

                    self.svg.set_dimension(float(root.attrs.get('width').rstrip('m')),
                                           float(root.attrs.get('height').rstrip('m')))

                for tag in root.contents:
                    if isinstance(tag, element.Tag):
                        if tag.name == 'title':
                            self.svg.set_title(tag.string)
                        elif tag.name == 'g':
                            self._parse_group(tag, current_context)
                        else:
                            self._parse_shape(tag, current_context)

    def _parse_group(self, tag_g: element.Tag, current_context: dict) -> None:
        # print('  Parsing G-tag', tag_g.attrs)
        # print('    IN CONTEXT:', current_context)
        context = current_context.copy()
        for attr, value in tag_g.attrs.items():
            context[attr] = value
        for tag in tag_g.contents:
            if isinstance(tag, element.Tag):
                if tag.name == 'g':
                    self._parse_group(tag, context)
                else:
                    self._parse_shape(tag, context)

    def _parse_shape(self, tag: element.Tag, current_context: dict) -> None:
        # print('  Parsing tag', tag.name, tag.attrs)
        # print('    IN CONTEXT:', current_context)

        if tag.name == 'path':
            points = tag.attrs['d']
            path = []
            for point in points.split(' '):
                if point:
                    if point.startswith('Z'):
                        path.append(path[0])
                        break
                    pair = point.strip('ML').split(',')
                    path.append((float(pair[0]), float(pair[1])))
            self.svg.add_path(Path(path, color=current_context['fill']))

        elif tag.name == 'rect':
            self.svg.add_rect(Rect(float(tag.attrs['x']), float(tag.attrs['y']), float(tag.attrs['width']),
                                   float(tag.attrs['height']), color=current_context['fill']))

        elif tag.name == 'polyline':
            points = tag.attrs['points']
            path = []
            for point in points.split(' '):
                if point:
                    pair = point.split(',')
                    path.append((float(pair[0]), float(pair[1])))
            self.svg.add_polyline(
                Polyline(path, float(current_context['stroke-width']), color=current_context['stroke']))

        elif tag.name == 'circle':
            self.svg.add_circle(Circle((float(tag.attrs['cx']), float(tag.attrs['cy'])), float(tag.attrs['r']),
                                       color=current_context['fill']))

        elif tag.name == 'desc' or tag.name == 'defs':
            pass

        else:
            print('Unused tag: ', tag.name, tag.attrs)
            print(' string: "', tag.string, '"')

    def get_svg(self) -> PcbLayout:
        return self.svg


# Пример использования
if __name__ == "__main__":
    # Примеры SVG содержимого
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

    sample_svg2 = '''
<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<svg width="17.52mm" height="16.29mm"
     viewBox="0 0 1752 1629"
     xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" version="1.2" baseProfile="tiny">
    <title>Proteus Design Suite SVG export</title>
    <desc>Created by Proteus Design Suite</desc>
    <defs>
    </defs>
    <g fill="none" stroke="black" stroke-width="1" fill-rule="evenodd" stroke-linecap="square" stroke-linejoin="bevel">

        <g fill="#ffffff" fill-opacity="1" stroke="none" transform="matrix(1,0,0,1,0,0)"
           font-family="MS Shell Dlg 2" font-size="291.042" font-weight="400" font-style="normal"
        >
            <rect x="0" y="0" width="1752" height="1629"/>
        </g>

        <g fill="#000000" fill-opacity="1" stroke="none" transform="matrix(1,0,0,1,0,0)"
           font-family="MS Shell Dlg 2" font-size="291.042" font-weight="400" font-style="normal"
        >
            <circle cx="791" cy="1361" r="12"/>
        </g>


        <g fill="none" stroke="#000000" stroke-opacity="1" stroke-width="25" stroke-linecap="round"
           stroke-linejoin="bevel" transform="matrix(1,0,0,1,0,0)"
           font-family="MS Shell Dlg 2" font-size="291.042" font-weight="400" font-style="normal"
        >
            <polyline fill="none" vector-effect="none" points="1035,513 1485,513 "/>
        </g>


        <g fill="#000000" fill-opacity="1" stroke="none" transform="matrix(1,0,0,1,0,0)"
           font-family="MS Shell Dlg 2" font-size="291.042" font-weight="400" font-style="normal"
        >
            <circle cx="1485" cy="513" r="12"/>
        </g>

        <g fill="none" stroke="#000000" stroke-opacity="1" stroke-width="25" stroke-linecap="round"
           stroke-linejoin="bevel" transform="matrix(1,0,0,1,0,0)"
           font-family="MS Shell Dlg 2" font-size="291.042" font-weight="400" font-style="normal"
        >
            <polyline fill="none" vector-effect="none" points="1485,513 1485,1188 "/>
        </g>

        <g fill="#000000" fill-opacity="1" stroke="none" transform="matrix(1,0,0,1,0,0)"
           font-family="MS Shell Dlg 2" font-size="291.042" font-weight="400" font-style="normal"
        >
            <circle cx="1485" cy="1188" r="12"/>
        </g>

        <g fill="none" stroke="#000000" stroke-opacity="1" stroke-width="25" stroke-linecap="round"
           stroke-linejoin="bevel" transform="matrix(1,0,0,1,0,0)"
           font-family="MS Shell Dlg 2" font-size="291.042" font-weight="400" font-style="normal"
        >
            <polyline fill="none" vector-effect="none" points="1485,1188 1312,1361 "/>
        </g>

        <g fill="#000000" fill-opacity="1" stroke="none" transform="matrix(1,0,0,1,0,0)"
           font-family="MS Shell Dlg 2" font-size="291.042" font-weight="400" font-style="normal"
        >
            <circle cx="1312" cy="1361" r="12"/>
        </g>

        <g fill="none" stroke="#000000" stroke-opacity="1" stroke-width="25" stroke-linecap="round"
           stroke-linejoin="bevel" transform="matrix(1,0,0,1,0,0)"
           font-family="MS Shell Dlg 2" font-size="291.042" font-weight="400" font-style="normal"
        >
            <polyline fill="none" vector-effect="none" points="1312,1361 791,1361 "/>
        </g>

        <g fill="#000000" fill-opacity="1" stroke="none" transform="matrix(1,0,0,1,0,0)"
           font-family="MS Shell Dlg 2" font-size="291.042" font-weight="400" font-style="normal"
        >
            <circle cx="791" cy="1361" r="12"/>
        </g>

        <g fill="none" stroke="#000000" stroke-opacity="1" stroke-width="25" stroke-linecap="round"
           stroke-linejoin="bevel" transform="matrix(1,0,0,1,0,0)"
           font-family="MS Shell Dlg 2" font-size="291.042" font-weight="400" font-style="normal"
        >
            <polyline fill="none" vector-effect="none" points="791,1361 715,1284 "/>
        </g>

        <g fill="#000000" fill-opacity="1" stroke="none" transform="matrix(1,0,0,1,0,0)"
           font-family="MS Shell Dlg 2" font-size="291.042" font-weight="400" font-style="normal"
        >
            <circle cx="715" cy="1284" r="12"/>
        </g>

        <g fill="none" stroke="#000000" stroke-opacity="1" stroke-width="25" stroke-linecap="round"
           stroke-linejoin="bevel" transform="matrix(1,0,0,1,0,0)"
           font-family="MS Shell Dlg 2" font-size="291.042" font-weight="400" font-style="normal"
        >
            <polyline fill="none" vector-effect="none" points="715,1284 715,1033 "/>
        </g>

        <g fill="#000000" fill-opacity="1" stroke="none" transform="matrix(1,0,0,1,0,0)"
           font-family="MS Shell Dlg 2" font-size="291.042" font-weight="400" font-style="normal"
        >
            <path vector-effect="none" fill-rule="evenodd"
                  d="M712,991 L718,991 L720,991 L722,992 L725,993 L727,995 L728,997 L729,999 L730,1001 L730,1004 L730,1062 L730,1065 L729,1067 L728,1069 L727,1071 L725,1073 L722,1074 L720,1075 L718,1075 L712,1075 L710,1075 L708,1074 L705,1073 L703,1071 L702,1069 L701,1067 L700,1065 L700,1062 L700,1004 L700,1001 L701,999 L702,997 L703,995 L705,993 L708,992 L710,991 L712,991"/>
        </g>

        <g fill="#000000" fill-opacity="1" stroke="none" transform="matrix(1,0,0,1,0,0)"
           font-family="MS Shell Dlg 2" font-size="291.042" font-weight="400" font-style="normal"
        >
            <path vector-effect="none" fill-rule="evenodd"
                  d="M993,516 L993,510 L993,508 L994,506 L995,503 L997,501 L999,500 L1001,499 L1003,498 L1006,498 L1064,498 L1067,498 L1069,499 L1071,500 L1073,501 L1075,503 L1076,506 L1077,508 L1077,510 L1077,516 L1077,518 L1076,520 L1075,523 L1073,525 L1071,526 L1069,527 L1067,528 L1064,528 L1006,528 L1003,528 L1001,527 L999,526 L997,525 L995,523 L994,520 L993,518 L993,516"/>
        </g>

        <g fill="#000000" fill-opacity="1" stroke="none" transform="matrix(1,0,0,1,0,0)"
           font-family="MS Shell Dlg 2" font-size="291.042" font-weight="400" font-style="normal"
        >
            <path vector-effect="none" fill-rule="evenodd"
                  d="M993,466 L993,460 L993,458 L994,456 L995,453 L997,451 L999,450 L1001,449 L1003,448 L1006,448 L1064,448 L1067,448 L1069,449 L1071,450 L1073,451 L1075,453 L1076,456 L1077,458 L1077,460 L1077,466 L1077,468 L1076,470 L1075,473 L1073,475 L1071,476 L1069,477 L1067,478 L1064,478 L1006,478 L1003,478 L1001,477 L999,476 L997,475 L995,473 L994,470 L993,468 L993,466"/>
        </g>

        <g fill="#000000" fill-opacity="1" stroke="none" transform="matrix(1,0,0,1,0,0)"
           font-family="MS Shell Dlg 2" font-size="291.042" font-weight="400" font-style="normal"
        >
            <rect x="425" y="423" width="530" height="530"/>
        </g>
    </g>
</svg>
    '''

    parser = SVGParser(svg_content=sample_svg2)
    parser.get_svg().print_geometry()
