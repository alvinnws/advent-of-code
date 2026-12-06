class DayFive():
    def __init__(self):
        return

    def read_input(self, filename):
        f = open(filename)
        self.buttons = f.readline().strip().replace('[','').replace(']','').split(' ')
        f.close()

    def press_buttons(self, values):
        new_values = values.copy()
        for value in values:
            for button in self.buttons:
                new_values.add(self.evaluate_press(button, value))
        return new_values

    def evaluate_press(self, button, value):
        return_val = ''
        if button == 'bksp':
            if value == '0':
                return_val = '0'
            else:
                new_value = value[:-1]
                if len(new_value) == 0:
                    return_val = '0'
                else:
                    return_val = new_value
        elif button == 'oct':
            return_val = "{0:o}".format(int(value))
        elif button[0] == '*':
            return_val = str(int(value)*int(button[1:]))
        elif button[0] == '/':
            return_val = str(int(value)//int(button[1:]))
        elif '->' in button:
            index = button.find('->')
            return_val = value.replace(button[:index], button[index+2:])
        else:
            if value == '0':
                return_val = button
            else:
                return_val = value + button
        if len(return_val) > 4:
            return value
        else:
            return return_val
    
    def solve_part_one(self):
        values = {'0'}
        for i in range(3):
            values = self.press_buttons(values)
        return sum(list(map(int, values)))

    def solve_part_two(self):
        values = {'0'}
        last_len = 0
        while len(values) != last_len:
            last_len = len(values)
            values = self.press_buttons(values)
        return sum(list(map(int, values)))

if __name__ == "__main__":
    day_five = DayFive()
    day_five.read_input('inputs/05.txt')
    print("Part 1:", day_five.solve_part_one())
    print("Part 2:", day_five.solve_part_two())

