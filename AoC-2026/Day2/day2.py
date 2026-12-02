
def step(current):
    path = 'roygbv'
    if(current == 'v'):
        return 'r'
    for i in range(6):
        if (current == path[i]):
            return path[i+1]

with open("input", "r", encoding="utf-8") as file:
    values = [x for x in file.read()]
values = sorted(values, key=lambda x: "rvbgyo".index(x))
current = 'r'
count = 0
for x in values:
    nf = True
    while nf:
        count += 1
        current = step(current)
        nf = current != x


print(count)
# So, we will have an input pattern
# we need to traverse roygbv according to that pattern
# make a function that returns the next character of the pattern
# every time it's called, increment
# if it matches, move to the next input
# if it doesn't increment and call again.
# 
# For maximum distance, we coudl rearrange the program itself, 
# or calculate the max distance every time
# go through the input, make a count of every letter
# make a greedy algo so the highest distance ones are kept consecutively.
# 
# Max distance, when adjacent are the same, 
# then go from very end of the list to closer to the current 
# first all r, v , b, g, y, o
# then 


