
def fuzzy(x):
    low = max(0, (50-x)/50)
    medium = max(0, 1-abs(x-50)/50)
    high = max(0, (x-50)/50)

    return [low, medium, high]


def washing_machine(dirt, clothes):
    d = fuzzy(dirt)
    c = fuzzy(clothes)

    rules = [
        [15, 20, 25],
        [30, 40, 50],
        [45, 55, 65]
    ]

    total = weight = 0

    for i in range(3):
        for j in range(3):
            w = min(d[i], c[j])
            total += w * rules[i][j]
            weight += w

    return total / weight


def main():
    dirt = float(input("Enter dirt level (0-100): "))
    clothes = float(input("Enter clothes quantity (0-100): "))

    if not (0 <= dirt <= 100 and 0 <= clothes <= 100):
        print("Invalid input")
    else:
        time = washing_machine(dirt, clothes)
        print("Washing Time:", round(time, 2), "minutes")


if __name__ == "__main__":
    main()
