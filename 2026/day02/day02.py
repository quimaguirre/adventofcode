mode = 'maximum' # 'normal' (part one) or 'maximum' (part two)

# Create a dict mapping a pair of colors with their distance
#    {(r, o) : 1, (r, y) : 2...}
# Create a dict mapping a color with the distance order
#    {'r': ['o', 'y', 'g', 'b', 'v', 'r']...}
pattern = 'roygbv'
steps_dict = {}
color_to_order = {c : [''] * len(pattern) for c in pattern}
for i in range(len(pattern)):
    color1 = pattern[i]
    for j in range(len(pattern)):
        color2 = pattern[j]
        dist = j - i
        # If distance is negative, sum 6 to correct it
        if dist <= 0:
            dist = dist + 6
        steps_dict[(color1, color2)] = dist
        color_to_order[color1][dist-1] = color2

# Read the input program
with open('input.txt') as input_fd:
    program = input_fd.readline().strip()
#program = 'obbvb' # Example 1
#program = 'rybryb' # Example 2

# Start calculation
position = 'r'
total_distance = 0
program = list(program)
print(f"Starting {mode} distance calculation...")
for i in range(len(program)):
    # Calculate distance between starting position and next waypoint using the
    # steps_dict
    waypoint = program[i]
    steps = steps_dict[(position, waypoint)]

    # If mode = 'maximum', check if there are available waypoints to be
    # rearranged in order to maximize the number of steps
    if mode == 'maximum' and steps < len(pattern):
        for dist in range(len(pattern), 0, -1):
            max_way = color_to_order[position][dist-1]
            if max_way in program[i:]:
                break
        # If there is an available waypoint with more steps than the default one
        # we rearrange them
        if steps_dict[(position, max_way)] > steps:
            print(f"Rearranging {waypoint} ({steps} steps) by {max_way} ({steps_dict[(position, max_way)]} steps)...")
            max_way_index = program[i:].index(max_way)
            program[i] = max_way
            program[i+max_way_index] = waypoint
            steps = steps_dict[(position, max_way)]
            waypoint = max_way

    total_distance += steps
    print(f"From {position} to {waypoint} ({steps} steps). Distance: {total_distance}")
    position = waypoint

print(f"Total distance: {total_distance}")
