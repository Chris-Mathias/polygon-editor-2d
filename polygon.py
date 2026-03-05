class Polygon:
    def __init__(self):
        self.points = []
        self.finished = False

    def add_point(self, point):
        if not self.finished:
            self.points.append(point)
            print(f"Ponto adicionado: ({point.x}, {point.y})")

    def finish(self):
        if len(self.points) >= 3:
            self.finished = True
            print("\nPolígono finalizado!")
            self.print_points()

    def reset(self):
        self.points.clear()
        self.finished = False
        print("\nPolígono resetado!")

    def print_points(self):
        print("\n--- Pontos do Polígono ---")
        for i, p in enumerate(self.points):
            print(f"P{i}: ({p.x}, {p.y})")

    def area(self):
        if len(self.points) < 3:
            return 0

        area = 0
        n = len(self.points)

        for i in range(n):
            x0, y0 = self.points[i].x, self.points[i].y
            x1, y1 = self.points[(i + 1) % n].x, self.points[(i + 1) % n].y
            area += x0 * y1 - x1 * y0

        return area / 2

    def centroid(self):
        if len(self.points) < 3:
            return None

        A = self.area()
        if A == 0:
            return None

        cx = 0
        cy = 0
        n = len(self.points)

        for i in range(n):
            x0, y0 = self.points[i].x, self.points[i].y
            x1, y1 = self.points[(i + 1) % n].x, self.points[(i + 1) % n].y
            cross = x0 * y1 - x1 * y0
            cx += (x0 + x1) * cross
            cy += (y0 + y1) * cross

        cx /= 6 * A
        cy /= 6 * A

        return self.points[0].__class__(cx, cy)

    def orientation(self):
        return "Anti-horário" if self.area() > 0 else "Horário"
