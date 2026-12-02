from typing import *
from template.problem import Problem

class Day02(Problem):
    def __init__(self, input: str, part: str):
        # Call the parent class constructor to initialize input and part
        self.instructions = input
        self.inp_map = {
            "r": 0,
            "o": 1,
            "y": 2,
            "g": 3,
            "b": 4,
            "v": 5
        }
        super().__init__(input, part)

    def get_distance(self, target, current):
        dist = (self.inp_map[target] - self.inp_map[current]) % 6
        return 6 if dist == 0 else dist
    
    def part1(self):
        """
        Implement the logic for part 1 of the problem.
        """
        total = 0
        current = 'r'
        for inst in self.instructions:
            total += self.get_distance(inst, current)
            current = inst
        return total

    def part2(self):
        """
        Implement the logic for part 2 of the problem.
        """
        
        ordered_list = []
        for inst in self.instructions:
            ordered_list.append((inst, self.inp_map[inst] if self.inp_map[inst] != 0 else 6))
        ordered_list = sorted(ordered_list, key=lambda item : item[1])
        current = "r"
        total = 0
        while len(ordered_list) > 0:
           target = ordered_list.pop() 
           dist = self.get_distance(target[0], current)
           current = target[0]
           total+=dist

        return total
