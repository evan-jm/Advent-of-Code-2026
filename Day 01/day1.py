def main():
    with open('input.txt', 'r') as f:
        dict = {}
        for line in f: dict[line.strip()] = dict.get(line.strip(), 0) + 1
        dict = sorted(dict.items(), key=lambda x:x[1])
    f.close()
    min_result = 1
    max_result = 1
    for k, v in dict[:3]: min_result *= int(k)
    for k, v in dict[-3:]: max_result *= int(k)
    print(min_result)
    print(max_result)

if __name__ == "__main__":
    main()