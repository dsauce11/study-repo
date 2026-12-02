from pathlib import Path
from collections import Counter
import math

def parse_txt_file(raw_data: str):
    return raw_data.strip().splitlines()

# Part 1
def identify_common_id(id_list: list):
    #get three most common ID
    #lets do a counter that does {(id: COUNT), (id2: COUNT2), ...}
    id_counter = Counter()
    for id in id_list:
        id_counter[id] += 1

    top_ids = [int(id) for id, total in (Counter(id_counter).most_common(3))]

    #part 2
    bottom_ids = [int(id) for id, total in (Counter(id_counter).most_common()[-3:])]

    mult = math.prod(top_ids)
    mult_bottom = math.prod(bottom_ids)

    return (f"top: {mult} , bottom: {mult_bottom}")




if __name__ == "__main__":
    # Load your puzzle input from a local file
    raw = Path("input.txt").read_text(encoding="utf-8")
    parsed_data = parse_txt_file(raw)
    mult = identify_common_id(parsed_data)
    
    #print(f"Part 1: {parsed_data}")
    #print(f"Type of Data: {type(parsed_data)}")
    print(mult)
