class Shape():
    def __init__(self, color: str = None):
        self.color = color

    def set_color(self, color: str):
        self.color = color

    def __repr__(self):
        return f"Shape(color='{self.color}')"

class Circle(Shape):
    def __init__(self, center: tuple[float, float], radius: float, color: str = None):
        super().__init__(color)
        self.radius = radius
        self.center = center

    def __repr__(self):
        return f"Circle(center={self.center}, r={self.radius}, color='{self.color}')"

class Rect(Shape):
    def __init__(self, x: float, y: float, width: float, height: float, color: str = None):
        super().__init__(color)
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def __repr__(self):
        return f"Rect(x={self.x}, y={self.y}, width={self.width}, height={self.height}, color='{self.color}')"

class Polyline(Shape):
    def __init__(self, points: list[tuple[float, float]], width: float, color: str = None):
        super().__init__(color)
        self.points = points
        self.width = width

    def __repr__(self):
        return f"Polyline(points={self.points}, width={self.width}, color='{self.color}')"

class Path(Shape):
    def __init__(self, path: list[tuple[float, float]], color: str = None):
        super().__init__(color)
        self.path = path

    def __repr__(self):
        return f"Path(path={self.path}, color='{self.color}')"

class PcbLayout():
    def __init__(self):
        self.dimension = (0, 0)
        self.viewbox = (0, 0, 0, 0)
        self.title = ''
        self.circles = []
        self.rects = []
        self.polylines = []
        self.paths = []
        self.colors = set()

    @property
    def x_scale(self) -> float:
        return self.dimension[0] / (self.viewbox[2] - self.viewbox[0])

    @property
    def y_scale(self) -> float:
        return self.dimension[1] / (self.viewbox[3] - self.viewbox[1])

    def set_viewbox(self, x_0: float, y_0: float, width: float, height: float) -> None:
        self.viewbox = (x_0, y_0, width, height)

    def set_dimension(self, width: float, height: float) -> None:
        self.dimension = (width, height)

    def set_title(self, title: str) -> None:
        self.title = title

    def add_circle(self, circle: Circle) -> None:
        self.colors.add(circle.color)
        self.circles.append(circle)

    def add_rect(self, rect: Rect) -> None:
        self.colors.add(rect.color)
        self.rects.append(rect)

    def add_polyline(self, polyline:Polyline) -> None:
        self.colors.add(polyline.color)
        self.polylines.append(polyline)

    def add_path(self, path:Path) -> None:
        self.colors.add(path.color)
        self.paths.append(path)

    def print_geometry(self) -> None:
        print(self.title)

        print('Dimension', self.dimension)
        print('ViewBox', self.viewbox)

        print('Shapes list:')
        for circle in self.circles:
            print(circle)

        for rect in self.rects:
            print(rect)

        for polyline in self.polylines:
            print(polyline)

        for path in self.paths:
            print(path)


if __name__ == "__main__":
    s = Shape('blue')
    print(s)

    s = Circle((10.0, 10.0), 5, 'blue')
    print(s)

    s = Rect(10.0, 10.0, 5.0, 5.0, 'blue')
    print(s)

    s = Polyline([(10.0, 10.0), (20.0, 20.0)], 5, 'blue')
    print(s)

    s = Polyline([(10.0, 10.0), (20.0, 20.0), (25.0, 15.0)], 5, 'blue')
    print(s)
