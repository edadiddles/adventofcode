import sys
from itertools import product

filename = sys.argv[1]

with open(filename, "r") as f:
    data = f.read().strip()


def get_func(instruction):
    func = None
    input = None
    if "*" in instruction:
        func = multiply
        input = instruction[1:]
    elif "/" in instruction:
        func = divide
        input = instruction[1:]
    elif "->" in instruction:
        func = replace
        input = instruction.split("->")
    elif "oct" == instruction:
        func = octal
    elif "bksp" == instruction:
        func = backspace
    else:
        func = append
        input = instruction

    return (func, input)


def append(input, val):
    if val == "0":
        val = ""
    return str(str(val)+str(input))


def multiply(input, val):
    return str(int(val)*int(input))


def divide(input, val):
    return str(int(int(val)/int(input)))


def replace(input, val):
    return val.replace(input[0], input[1])


def octal(_, val):
    if val == "0":
        return str(val)

    oct = []
    k = 10
    m = int(val)
    while len(oct) == 0:
        p = pow(8, k)
        v = int(m/p)
        if v >= 1 and v < p:
            oct = [0]*(k+1)
        elif v == 0:
            oct = [0]*(k+1)
        elif v > p:
            k *= 2
        elif v < 1:
            k = int(k/2)
    while k > -1:
        p = pow(8, k)
        v = int(m/p)
        m = m % p
        oct[k] = str(v)
        k -= 1

    return str(int("".join(oct[::-1])))


def backspace(_, val):
    v = val[:-1]
    if v == "":
        v = "0"
    return str(v)


buttons = data.split(" ")
max_num_presses = 3
seq_list = []
for i in range(max_num_presses+1):
    seq_list.extend(list(product(buttons, repeat=i)))

output_set = set()
for seq in seq_list:
    output = "0"
    for button in seq:
        instruction = button[1:-1]
        (func, input) = get_func(instruction)

        output = func(input, output)

    output_set.add(int(output))

sum = 0
for val in output_set:
    sum += int(val)

print(f"sum of {max_num_presses}-outputs", sum)

