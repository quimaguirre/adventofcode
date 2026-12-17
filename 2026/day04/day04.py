from itertools import product
import math

def get_all_possible_restored_barcodes(barcode):
    colors = ['r', 'o', 'y', 'g', 'b', 'v']
    num_unknown = barcode.count('?')
    num_possibilities = len(colors) ** num_unknown # Number of possibilities is exponential
    comb_elements = list(product(colors, repeat=num_unknown))
    possibilities = [barcode.copy() for _ in range(num_possibilities)]
    element_index = 0
    for i in range(len(barcode)):
        letter = barcode[i]
        if letter == '?':
            for p in range(len(possibilities)):
                color = comb_elements[p][element_index]
                possibilities[p][i] = color
            element_index += 1
    return possibilities

def get_shortest_instruction(possibilities):
    for len_instruction in range(1, len(possibilities[0])+1):
        for possibility in possibilities:
            instruction = possibility[0:len_instruction]
            attempt = instruction * math.ceil(len(possibility) / len_instruction)
            attempt = attempt[0:len(possibility)]
            if attempt == possibility:
                return instruction, possibility

num_instructions = 0
with open('input.txt') as input_fd:
    for line in input_fd:
        barcode = list(line.strip())
        possibilities = get_all_possible_restored_barcodes(barcode)
        instruction, restored_barcode = get_shortest_instruction(possibilities)
        print(f"Barcode: {barcode}. Instruction: {instruction}. Restored: {restored_barcode}. Length: {len(instruction)}")
        num_instructions += len(instruction)

print(f"Total number of instructions: {num_instructions}")
