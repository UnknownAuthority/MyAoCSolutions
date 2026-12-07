def check(input, current_pos, side_length):
    vertice_below = tuple(map(sum, zip( current_pos, (0, side_length))))
    vertice_diagonal = tuple(map(sum, zip( current_pos, (side_length, side_length))))
    return vertice_below in input and vertice_diagonal in input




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
for key in input:
    for side_length in range(1,map_size[0]-key[0]):
        if (key[0] + side_length, key[1]) in input:
            if(check(input, key, side_length)):
                #print(key)
                count += 1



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