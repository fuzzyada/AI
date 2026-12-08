def read_level(prompt):
    while True:
        try:
            value = float(input(prompt))
            if 0 <= value <= 10:
                return value
        except ValueError:
            pass
        print("Enter a number from 0 to 10.")

def memberships(value):
    low = max(0, 1 - value / 5)
    medium = max(0, 1 - abs(value - 5) / 5)
    high = max(0, (value - 5) / 5)
    return [low, medium, high]

dirt = read_level("Dirt level (0-10): ")
load = read_level("Quantity of clothes (0-10): ")
dirt_levels = memberships(dirt)
load_levels = memberships(load)
minutes = [[10, 20, 30], [25, 35, 45], [40, 50, 60]]
weighted_time = 0
total_strength = 0
for i in range(3):
    for j in range(3):
        strength = min(dirt_levels[i], load_levels[j])
        weighted_time += strength * minutes[i][j]
        total_strength += strength
wash_time = weighted_time / total_strength
print("Washing time:", round(wash_time, 1), "minutes")
