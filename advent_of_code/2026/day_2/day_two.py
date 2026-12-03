from pathlib import Path
from collections import Counter
import math

key = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

def parse_txt_file(raw_data: str):
    return (raw_data.strip().lower())

# Part 1
def total_ditance_traveled(raw_program: str):
    step_counter = 0 
    index = 1 # no matter where it starts, it has to go onto the next one
    for i in raw_program:
        # step logic
        curr_letter_cycle = i
        step_counter, index = walker(index, step_counter, curr_letter_cycle)
    return step_counter
        
def walker(index: int, step_counter: int, curr_waypoint):
    pattern = 'roygbv'
    i = index
    while True: 
        if pattern[i] == curr_waypoint:
            step_counter += 1
            return step_counter, (((i + 1) % len(pattern)))
        else:
            i = (i + 1) % len(pattern)
            step_counter += 1

#Part 2
def rearrange(raw_program: str):
    index = getIndexOfFirstLetter(raw_program)
    best_sorted = raw_program[index]
    raw_list = list(raw_program)
    raw_list.pop(index)

    i = 0
    while i < len(raw_list):
        a = best_sorted[-1] #get the last position
        next_letter = getIndexMaxStepLetter(a, raw_list)
        best_sorted += raw_list[next_letter]
        raw_list.pop(next_letter)
        
    return best_sorted

            
def getIndexOfFirstLetter(raw_string: str):
    for k in key:
        index = raw_string.find(k)
        if index == -1:
            continue
        else:
            return index

def getIndexMaxStepLetter(curr_letter:str, raw_list: list):
    max_steps = 0
    return_index = 0
    for k in key:
        try:
            idx = raw_list.index(k)
        except:
            continue

        a = key.get(curr_letter)
        b =  key.get(raw_list[idx])

        if (a < b):
            diff = b - a
        if ( a >= b):
            diff = (b - a) + 6

        if diff >= max_steps :
            max_steps = diff
            return_index = idx

    return return_index



if __name__ == "__main__":
    # Load your puzzle input from a local file
    raw = Path("input.txt").read_text(encoding="utf-8")
    parsed_data = parse_txt_file(raw)
    total_steps = total_ditance_traveled(parsed_data)
    
    #print(f"Part 1: {parsed_data}")
    #print(f"Type of Data: {type(parsed_data)}")
    print(total_steps)
    print(total_ditance_traveled(rearrange(parsed_data)))

