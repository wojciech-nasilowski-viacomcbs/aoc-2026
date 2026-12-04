def parse(text):
    return text.strip().splitlines()


def fits_pattern_length(barcode, pattern_length):
    pattern_slots = [None] * pattern_length
    for index, color in enumerate(barcode):
        if color == "?":
            continue
        slot = index % pattern_length
        if pattern_slots[slot] is None:
            pattern_slots[slot] = color
        elif pattern_slots[slot] != color:
            return False
    return True


def min_instructions(barcode):
    for pattern_length in range(1, len(barcode) + 1):
        if fits_pattern_length(barcode, pattern_length):
            return pattern_length
    return len(barcode)


def part1(barcodes):
    return sum(min_instructions(barcode) for barcode in barcodes)


def part2(barcodes):
    return min_instructions("".join(barcodes))
