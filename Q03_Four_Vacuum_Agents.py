initial = ["dust", "vacuum", "clean", "dust", "dust"]

def run(kind):
    rooms = initial.copy()
    position = rooms.index("vacuum")
    rooms[position] = "clean"
    memory = ["unknown"] * len(rooms)
    print("\n", kind, "starts in room", position + 1)
    while "dust" in rooms:
        if kind == "Model-based":
            memory[position] = rooms[position]
        if rooms[position] == "dust":
            rooms[position] = "clean"
            print("Clean room", position + 1)
            if kind == "Model-based":
                memory[position] = "clean"
            continue
        if kind == "Simple reflex":
            if position == len(rooms) - 1:
                target = 0
            else:
                target = position + 1
        else:
            best_score = float("-inf")
            for i in range(len(rooms)):
                distance = abs(i - position)
                if kind == "Model-based":
                    if memory[i] != "unknown":
                        continue
                    score = -distance
                else:
                    if rooms[i] != "dust":
                        continue
                    score = -i
                    if kind == "Utility-based":
                        nearby = rooms[max(0, i-1):i+2].count("dust") - 1
                        score = 10 + nearby - 2 * distance
                if score > best_score:
                    target = i
                    best_score = score
            if target > position:
                target = position + 1
            else:
                target = position - 1
        position = target
        print("Move to room", position + 1)
    print("Finished:", rooms)

for agent in ["Simple reflex", "Model-based", "Goal-based", "Utility-based"]:
    run(agent)
