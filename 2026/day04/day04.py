def test_instructions(barcode):
    # Define the lengths of the instructions to test
    instruction_lengths = range(1, len(barcode)+1)
    for l in instruction_lengths:
        # Define the instruction to be checked
        instruction = barcode[0:l]
        #print(f"Instruction: {instruction}")
        instruction_mod = instruction.copy()
        # Get the unknown indexes from the instruction
        unknown_indexes = [i for i, val in enumerate(instruction) if val == '?']
        instruction_works = True
        chunk_start = l
        while chunk_start < len(barcode):
            # Define the chunk (starts after the instruction and has the length
            # of the instruction)
            if (chunk_start + l) > len(barcode):
                # If we are at the end of the barcode, we cut both the chunk and
                # the instruction
                chunk = barcode[chunk_start:len(barcode)]
                instruction_mod = instruction_mod[0:len(chunk)]
            else:
                chunk = barcode[chunk_start:chunk_start+l]
            # We substitute the positions with unknown characters from both the
            # instruction and the chunk to enable a match
            if '?' in instruction_mod:
                instruction_mod = [chunk[i] if val == '?' else val for i, val in enumerate(instruction_mod)]
            chunk_mod = [instruction_mod[i] if val == '?' else val for i, val in enumerate(chunk)]
            #print(f"Instruction (mod): {instruction_mod}\nChunk: {chunk}\nChunk (mod): {chunk_mod}")
            if chunk_mod != instruction_mod:
                instruction_works = False
                break
            chunk_start = chunk_start+l

        if instruction_works:
            return instruction

def modify_instruction(instruction, chunk):
    instruction_mod = [chunk[i] if val == '?' else val for i, val in enumerate(instruction)]

mode = 'part2' # part1 or part2
num_instructions = 0
barcodes = []
with open('input.txt') as input_fd:
    for line in input_fd:
        barcodes.append(list(line.strip()))

if mode == 'part2':
    barcodes = [[letter for barcode in barcodes for letter in barcode]]

for barcode in barcodes:
    instruction = test_instructions(barcode)
    print(f"Barcode: {barcode}. Instruction: {instruction}. Length: {len(instruction)}")
    num_instructions += len(instruction)

print(f"Total number of instructions: {num_instructions}")
