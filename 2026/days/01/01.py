from typing import *
from template.problem import Problem
import heapq

class Day01(Problem):


    def __init__(self, input: str, part: str):
        # Call the parent class constructor to initialize input and part
        self.ids:dict[str:int] = {}
        super().__init__(input, part)
    
    def part1(self):
        """
        Implement the logic for part 1 of the problem.
        """
        for id in self.input:
            if id not in self.ids:
                self.ids[id] = 1
            else:
                self.ids[id] += 1
        
        numbers: list = []
        for key in self.ids.keys():
            heapq.heappush(numbers, (self.ids[key], key))
        largest = heapq.nlargest(3, numbers)
        total = 1
        for element in largest:
            total *= int(element[1])
        return total

    def part2(self):
        """
        Implement the logic for part 1 of the problem.
        """
        for id in self.input:
            if id not in self.ids:
                self.ids[id] = 1
            else:
                self.ids[id] += 1
        
        numbers: list = []
        for key in self.ids.keys():
            heapq.heappush(numbers, (self.ids[key], key))
        largest = heapq.nsmallest(3, numbers)
        total = 1
        for element in largest:
            total *= int(element[1])
        return total
