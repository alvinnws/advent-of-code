class DayFour():
    def __init__(self):
        return

    def read_input(self, filename):
        f = open(filename)
        self.barcodes = [line.strip() for line in f]
        f.close()

    def solve_part_one(self):
        answer = 0
        for barcode in self.barcodes:
            scanner = BarcodeScanner(barcode)
            answer += scanner.find_minimum()
        return answer

    def solve_part_two(self):
        answer = 0
        barcode = ''.join(self.barcodes)
        scanner = BarcodeScanner(barcode)
        answer += scanner.find_minimum()
        return answer

class BarcodeScanner():
    def __init__(self, barcode):
        self.barcode = barcode
        return

    def check_instruction(self, instruction):
        if len(instruction) == 0: return False
        i, j = 0, 0
        while i < len(self.barcode):
            if self.barcode[i] != '?' and self.barcode[i] != instruction[j]:
                return False
            i += 1
            j = (j+1) % len(instruction)
        return True

    def verify_length(self, n):
        positions = [None for i in range(n)]
        for i in range(0,len(self.barcode), n):
            for j in range(n):
                if i+j >= len(self.barcode):
                    continue
                if self.barcode[i+j] == '?':
                    continue
                if positions[j] is None:
                    positions[j] = self.barcode[i+j]
                elif positions[j] != self.barcode[i+j]:
                    return False
        return True
    
    def find_minimum(self):
        for i in range(1, len(self.barcode)+1):
            if self.verify_length(i):
                return i
        return 0


if __name__ == "__main__":
    day_four = DayFour()
    day_four.read_input('inputs/04.txt')
    print("Part 1:", day_four.solve_part_one())
    print("Part 2:", day_four.solve_part_two())

