class DaySix():
    def __init__(self):
        return

    def read_input(self, filename):
        self.lights = {}
        f = open(filename)
        for line in f:
            light_ids = list(map(int, line.strip().replace('-',',').split(',')))
            if light_ids[0] not in self.lights:
                self.lights[light_ids[0]] = Light(light_ids[0])
            light = self.lights[light_ids[0]]
            for neighbour_id in light_ids[1:]:
                if neighbour_id not in self.lights:
                    self.lights[neighbour_id] = Light(neighbour_id)
                light.add_neighbour(self.lights[neighbour_id])
        f.close()
        self.find_edges_corners()
        self.make_grid()

    def find_edges_corners(self):
        self.corner_lights = set()
        self.edge_lights = set()
        for light in sorted(list(self.lights.values()), key=lambda x: x.id):
            if len(light.neighbours) == 2:
                self.corner_lights.add(light.id)
            elif len(light.neighbours) == 3:
                self.edge_lights.add(light.id)

    def get_top_edge(self):
        start = self.lights[next(iter(self.corner_lights))]
        start.queued = True
        start.neighbours[0].queued = True
        queue = [start.neighbours[0]]
        edge = [start, start.neighbours[0]]
        while queue:
            light = queue.pop(0)
            for neighbour in light.neighbours:
                if (neighbour.id in self.edge_lights) and not neighbour.queued:
                    neighbour.queued = True
                    queue.append(neighbour)
                    edge.append(neighbour)
        for neighbour in edge[-1].neighbours:
            if neighbour.id in self.corner_lights and not neighbour.queued:
                neighbour.queued = True
                edge.append(neighbour)
        return edge

    def make_grid(self):
        edge = self.get_top_edge()
        x, y = 0, 0
        while edge:
            new_edge, x = [], 0
            for light in edge:
                light.x, light.y = x, y
                for neighbour in light.neighbours:
                    if not neighbour.queued:
                        new_edge.append(neighbour)
                        neighbour.queued = True
                x += 1
            y += 1
            edge = new_edge
        self.width = x
        self.height = y

    def solve_part_one(self):
        for light in list(self.lights.values()):
            if light.x == self.width//2 and light.y == self.height//2:
                return light.id

    def solve_part_two(self):
        lights = self.lights
        if 30-lights[1].x == 59-lights[2].x or 30+lights[1].x == 59+lights[2].x:
            for light in list(lights.values()):
                light.y, light.x = light.x, light.y
        if 30-lights[1].y == 59-lights[2].y:
            lights[2026].y = lights[2026].y + 30-lights[1].y
        else:
            lights[2026].y = -lights[2026].y + 30+lights[1].y
        if 47-lights[1].x == 29-lights[2].x:
            lights[2026].x = lights[2026].x + 47-lights[1].x
        else:
            lights[2026].x = -lights[2026].x + 47+lights[1].x
        return f"{lights[2026].x},{lights[2026].y}"

class Light():
    def __init__(self, id):
        self.id = id
        self.neighbours = []
        self.queued = False

    def add_neighbour(self, other):
        self.neighbours.append(other)
        other.neighbours.append(self)

if __name__ == "__main__":
    day_six = DaySix()
    day_six.read_input('inputs/06.txt')
    print("Part 1:", day_six.solve_part_one())
    print("Part 2:", day_six.solve_part_two())

