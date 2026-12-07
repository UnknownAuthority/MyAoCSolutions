def check(input, current_pos, next_pos):
    diff_y = next_pos[1] - current_pos[1]
    diff_x = next_pos[0] - current_pos[0] 
    vertice_below_current = tuple(map(sum, zip( current_pos, (-diff_y,diff_x))))
    
    vertice_below_next = tuple(map(sum, zip( next_pos, (-diff_y,diff_x))))

    return vertice_below_current in input and vertice_below_next in input and input[vertice_below_next] == '#' and input[vertice_below_current] == '#'
# two squares are made for each line, as we go over each point, we may only take the lower square to avoid double counting

with open("input.txt", "r", encoding="utf-8") as file:
    values =  file.read().splitlines()
map_size = (len(values[0]),len(values))
input = {}
count = 0

for y in range(map_size[1]):
    for x in range(map_size[0]):
        # filter all the hashes
        if values[y][x] == '#':
            input[(x,y)] = values[y][x]
for key_1 in input:
    for key2 in input:
        if key_1 == key2 or input[key2] != '#': continue
        if check(input, key_1, key2):
            count += 1
    input[key_1] = 'Done'




print(count)

file.close()
# Alright, to check if it's a square, we start from the left
# look for hashes and if one's found, move to the right
# if on the right, one hash is found, take that as side length
# check for the other two based on the side length
# if hash is [0][0], [0][5], then check [5][0] and [5][5] basically, 
# [current_x][current_y], [current_x + side_length][current_y]
# [current_x][current_y + side_length], [current_x + side_length][current_y + side_length]
# 
# As the sides of a square are perpendicular to each other, 
# ANY square's other two points can be found by adding/ subtracting the difference in x val/ y val
# so running over the two points of our side gives current_pos + (-diff_y,diff_x) gives us the points 
#