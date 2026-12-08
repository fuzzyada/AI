rooms = ["dust", "clean", "vacuum", "dust", "dust"]
position = rooms.index("vacuum")
rooms[position] = "clean"
print("Start in room", position + 1)
dust = []
for i in range(len(rooms)):
    if rooms[i] == "dust":
        dust.append(i)
if dust:
    left, right = dust[0], dust[-1]
    targets = [left, right]
    if abs(position - right) < abs(position - left):
        targets = [right, left]
    for target in targets:
        while position != target:
            if position < target:
                position += 1
            else:
                position -= 1
            print("Move to room", position + 1)
            if rooms[position] == "dust":
                rooms[position] = "clean"
                print("Clean room", position + 1)
print("Finished:", rooms)
