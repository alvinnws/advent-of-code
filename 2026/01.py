class DayOne():
    def read_input(self, filename):
        f = open(filename)
        counts = {}
        for line in f:
            number = int(line.strip())
            if number in counts:
                counts[number] += 1
            else:
                counts[number] = 1
        self._sorted_counts = sorted(counts.items(), key=lambda x: x[1])
        f.close()

    def solve_part_one(self):
        answer = 1
        for number, count in self._sorted_counts[-3:]:
            answer *= number
        print("Part One:", answer)

    def solve_part_two(self):
        answer = 1
        for number, count in self._sorted_counts[:3]:
            answer *= number
        print("Part Two:", answer)

if __name__ == "__main__":
    day_one = DayOne()
    day_one.read_input('inputs/01.txt')
    day_one.solve_part_one()
    day_one.solve_part_two()
