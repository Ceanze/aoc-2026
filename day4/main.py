def validate_patern(pattern, barcode):
    resolved = list(pattern)
    for i, barcode_char in enumerate(barcode):
        j = i % len(pattern)
        if barcode_char == "?":
            continue

        if resolved[j] == "?":
            resolved[j] = barcode_char
        elif resolved[j] != barcode_char:
            return False

    return True

def part1():
    with open("input.txt") as f:
        barcodes = [line for line in f.read().splitlines()]

    total_instructions = 0
    for barcode in barcodes:
        pattern = ""
        instructions = 0
        for i in range(len(barcode)):
            pattern += barcode[i]
            if validate_patern(pattern, barcode):
                instructions = len(pattern)
                break

        total_instructions += instructions
        print(f"Barcode: {barcode}, Instructions: {instructions}")
            

    print(total_instructions)

def part2():
    with open("input.txt") as f:
        barcode = "".join([line for line in f.read().splitlines()])

    total_instructions = 0
    pattern = ""
    instructions = 0
    for i in range(len(barcode)):
        pattern += barcode[i]
        if validate_patern(pattern, barcode):
            instructions = len(pattern)
            break

    total_instructions += instructions
    print(f"Barcode: {barcode}, Instructions: {instructions}")
            

    print(total_instructions)


if __name__ == "__main__":
    # part1()
    part2()