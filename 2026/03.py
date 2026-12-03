class DayThree():
    def __init__(self):
        return

    def read_input(self, filename):
        f = open(filename)
        self.trees = []
        for line in f:
            self.trees.append([True if c == '#' else False for c in line.strip()])
        self.x = len(self.trees)
        self.y = len(self.trees[0])
        f.close()

    def find_squares(self, i, j):
        squares = 0
        delta = 1
        while delta < self.x:
            if (self.is_valid_tree(i+delta, j)
                    and self.is_valid_tree(i, j+delta)
                    and self.is_valid_tree(i+delta, j+delta)):
                squares += 1
            delta += 1
        return squares

    def find_squares_rotated(self, i, j):
        squares = 0
        width = 1
        while width < self.x:
            horz, vert = width, 0
            while horz:
                if (self.is_valid_tree(i+horz, j+vert)
                        and self.is_valid_tree(i-vert, j+horz)
                        and self.is_valid_tree(i+horz-vert, j+horz+vert)):
                    squares += 1
                horz -= 1
                vert += 1
            width += 1
        return squares

    def is_valid_tree(self, i, j):
        return self.valid_coord(i, j) and self.trees[i][j]

    def valid_coord(self, i, j):
        if not 0 <= i < self.x: return False
        if not 0 <= j < self.y: return False
        return True

    def solve_part_one(self):
        answer = 0
        for i in range(self.x-1):
            for j in range(self.y-1):
                if self.trees[i][j]:
                    answer += self.find_squares(i, j)
        return answer

    def solve_part_two(self):
        answer = 0
        for i in range(self.x-1):
            for j in range(self.y-1):
                if self.trees[i][j]:
                    answer += self.find_squares_rotated(i, j)
        return answer

if __name__ == "__main__":
    day_three = DayThree()
    day_three.read_input('inputs/03.txt')
    print("Part 1:", day_three.solve_part_one())
    print("Part 2:", day_three.solve_part_two())

