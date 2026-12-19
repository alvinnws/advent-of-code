import math

class DayEight():
    def __init__(self):
        return

    def read_input(self, filename):
        f = open(filename)
        self.seed = [c for c in f.readline().strip().split(" ")[1]]
        self.start = int(f.readline().strip().split(" ")[-1])
        self.length = int(f.readline().strip().split(" ")[-1])
        f.close()
        self.memory = {}
        for i, c in enumerate(self.seed):
            self.memory[i+1] = c

    def get_char(self, x):
        """
        n  | x  |  y
        1    1     1
        2    3     2
             2     3
        3    5     4
             4     5
             3     6
        4    7     7
             6     8
             5     9
             4     10
        5    9     11
             8     12
             7     13
             6     14
             5     15
        n = iteration number
        x = 1-index of seed
        y = 1-index of seed extension
        
        seed: abcde
        result: abcdeacbedccaed
                     ^ start of extension
        """
        if x in self.memory:
            return self.memory[x]
        y = x-len(self.seed)
        n = self.get_iteration(y)
        start_extension = self.get_pos(n)
        x_init = 1+(n-1)*2
        ref_x = start_extension-(y-x_init)
        self.memory[x] = self.get_char(ref_x)
        return self.memory[x]

    def get_pos(self, n):
        return ((n-0.5)**2+1.75)//2

    def get_iteration(self, extension):
        return (math.sqrt(2*extension-1.75)+0.5)//1
        
    def solve_part_one(self):
        password = []
        for i in range(self.start, self.start+self.length):
            password.append(self.get_char(i))
        return ''.join(password)

    def solve_part_two(self):
        self.real_start = self.start+100000000000000
        password = []
        for i in range(self.real_start, self.real_start+self.length):
            password.append(self.get_char(i))
        return ''.join(password)


if __name__ == "__main__":
    day_eight = DayEight()
    day_eight.read_input('inputs/08.txt')
    print("Part 1:", day_eight.solve_part_one())
    print("Part 2:", day_eight.solve_part_two())

