
import sys
from pathlib import Path

# Hack instruction tables
DEST = {
    "": "000", "M": "001", "D": "010", "MD": "011",
    "A": "100", "AM": "101", "AD": "110", "AMD": "111"
}

JUMP = {
    "": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
    "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"
}

COMP = {
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "M": "1110000",
    "!D": "0001101", "!A": "0110001", "!M": "1110001",
    "-D": "0001111", "-A": "0110011", "-M": "1110011",
    "D+1": "0011111", "A+1": "0110111", "M+1": "1110111",
    "D-1": "0001110", "A-1": "0110010", "M-1": "1110010",
    "D+A": "0000010", "D+M": "1000010",
    "D-A": "0010011", "D-M": "1010011",
    "A-D": "0000111", "M-D": "1000111",
    "D&A": "0000000", "D&M": "1000000",
    "D|A": "0010101", "D|M": "1010101"
}

# Predefined symbols
symbols = {
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    "SCREEN": 16384, "KBD": 24576
}

for i in range(16):
    symbols["R" + str(i)] = i


def clean_file(filename):
    """Remove comments and blank lines."""
    instructions = []

    with open(filename, "r") as file:
        for line in file:
            line = line.split("//")[0].strip()
            if line:
                instructions.append(line)

    return instructions


def first_pass(instructions):
    """Find labels and store their ROM addresses."""
    rom_address = 0

    for instruction in instructions:
        if instruction.startswith("(") and instruction.endswith(")"):
            label = instruction[1:-1].strip()
            if label not in symbols:
                symbols[label] = rom_address
        else:
            rom_address += 1


def convert_a(instruction, next_variable):
    """Convert A-instruction to 16-bit binary."""
    value = instruction[1:]

    if value.isdigit():
        address = int(value)
    else:
        if value not in symbols:
            symbols[value] = next_variable
            next_variable += 1
        address = symbols[value]

    if address < 0 or address > 32767:
        raise ValueError("A-instruction address out of range: " + value)

    return format(address, "016b"), next_variable


def convert_c(instruction):
    """Convert C-instruction to binary."""
    dest = ""
    jump = ""

    if "=" in instruction:
        dest, instruction = instruction.split("=", 1)

    if ";" in instruction:
        instruction, jump = instruction.split(";", 1)

    if instruction not in COMP:
        raise ValueError("Invalid comp instruction: " + instruction)

    if dest not in DEST:
        raise ValueError("Invalid destination: " + dest)

    if jump not in JUMP:
        raise ValueError("Invalid jump: " + jump)

    return "111" + COMP[instruction] + DEST[dest] + JUMP[jump]


def second_pass(instructions):
    """Translate instructions into Hack binary."""
    machine_code = []
    next_variable = 16

    for instruction in instructions:
        if instruction.startswith("(") and instruction.endswith(")"):
            continue

        if instruction.startswith("@"):
            binary, next_variable = convert_a(instruction, next_variable)
        else:
            binary = convert_c(instruction)

        machine_code.append(binary)

    return machine_code


def assemble(filename):
    instructions = clean_file(filename)

    first_pass(instructions)
    machine_code = second_pass(instructions)

    output_file = Path(filename).with_suffix(".hack")

    with open(output_file, "w") as file:
        for code in machine_code:
            file.write(code + "\n")

    print("Assembly successful!")
    print("Output file:", output_file)
    print("Total instructions:", len(machine_code))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python assembler.py filename.asm")
    else:
        assemble(sys.argv[1])
