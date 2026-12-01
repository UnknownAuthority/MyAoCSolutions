with open("input", "r", encoding="utf-8") as file:
    values = [int(x) for x in file.read().splitlines()]
keys = set(values)
item_count={}
for x in keys:
    item_count[x] = values.count(x)
item_count = sorted(item_count.items(), key= lambda item: item[1], reverse=True)
#highest
print(item_count[0][0] * item_count[1][0] * item_count[2][0])
#lowest
print(item_count[-1][0] * item_count[-2][0] * item_count[-3][0])