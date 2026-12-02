class DayTwo():
    def __init__(self):
        self.letter_map = {}
        for i, c in enumerate('roygbv'):
            self.letter_map[c] = i

    def read_input(self, filename):
        f = open(filename)
        line = f.readline().strip()
        self.sequence = [c for c in line]
        f.close()

    def solve_part_one(self):
        answer = 0
        state = 0
        for c in self.sequence:
            next_state = self.letter_map[c]
            answer += next_state-state
            if next_state <= state:
                answer += 6
            state = next_state
        return answer

    def solve_part_two(self):
        self.sequence.sort(key=lambda x: self.letter_map[x] if self.letter_map[x] else 7, reverse=True)
        return self.solve_part_one()

if __name__ == "__main__":
    day_two = DayTwo()
    day_two.read_input('inputs/02.txt')
    print("Part 1:", day_two.solve_part_one())
    print("Part 2:", day_two.solve_part_two())

