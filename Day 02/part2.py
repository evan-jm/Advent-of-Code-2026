next_colors = ['v', 'b', 'g', 'y', 'o']
cur_letter = "r"

colors = "roygbv"

with open('program.txt', 'r') as f:
    content = f.read().strip()

counts = {}
for char in content:
    counts[char] = counts.get(char, 0) + 1


def main():
    travelled = 0

    while sum(counts.values()) > 0:
        travelled += mapping()

    return travelled


def mapping():
    global cur_letter

    if has_map(cur_letter):
        counts[cur_letter] -= 1
        return 6

    else:
        if not next_colors:
            return 0

        target = next_colors.pop(0)

        if has_map(target):
            distance = (colors.index(target) - colors.index(cur_letter)) % 6

            if distance == 0:
                distance = 6

            cur_letter = target
            counts[target] -= 1

            return distance

        return mapping()


def has_map(target):
    return counts.get(target, 0) > 0


if __name__ == "__main__":
    print(main())