# Triangular Membership Function

def triangle(x, a, b, c):

    if x < a or x > c:
        return 0

    if x == b:
        return 1

    if x < b:
        if a == b:
            return 1
        return (x-a)/(b-a)

    if b == c:
        return 1

    return (c-x)/(c-b)


# Take input

dirt = float(input("Enter dirt level (0-100): "))
clothes = float(input("Enter clothes quantity (0-10 kg): "))


# Fuzzy sets for dirt level

dirt_sets = {
    "Low": (0, 0, 50),
    "Medium": (0, 50, 100),
    "High": (50, 100, 100)
}


# Fuzzy sets for clothes quantity

clothes_sets = {
    "Small": (0, 0, 5),
    "Medium": (0, 5, 10),
    "Large": (5, 10, 10)
}


# Fuzzy sets for washing time

time_sets = {
    "Short": (0, 0, 40),
    "Medium": (20, 60, 100),
    "Long": (60, 120, 120)
}


# Fuzzification

d = {}
q = {}

for name in dirt_sets:
    d[name] = triangle(dirt, *dirt_sets[name])

for name in clothes_sets:
    q[name] = triangle(clothes, *clothes_sets[name])


# Fuzzy Rules

rules = [
    ("Low", "Small", "Short"),
    ("Low", "Medium", "Short"),
    ("Low", "Large", "Medium"),

    ("Medium", "Small", "Medium"),
    ("Medium", "Medium", "Medium"),
    ("Medium", "Large", "Long"),

    ("High", "Small", "Long"),
    ("High", "Medium", "Long"),
    ("High", "Large", "Long")
]


# Rule Evaluation and Aggregation

output = [0] * 121

for dirt_name, clothes_name, time_name in rules:

    strength = min(d[dirt_name], q[clothes_name])

    a, b, c = time_sets[time_name]

    for t in range(121):

        value = min(strength, triangle(t, a, b, c))

        output[t] = max(output[t], value)


# Defuzzification (Centroid Method)

numerator = 0
denominator = 0

for t in range(121):

    numerator += t * output[t]
    denominator += output[t]


if denominator == 0:
    print("Invalid input or no fuzzy output")

else:
    washing_time = numerator / denominator

    print("\nWashing Time:", round(washing_time, 2), "minutes")