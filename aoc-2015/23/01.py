import re

p = 0
registers = {
    "a": 0,
    "b": 0,
}

def hlf(r):
    global p
    registers[r] //= 2
    p += 1

def tpl(r):
    global p
    registers[r] *= 3
    p += 1

def inc(r):
    global p
    registers[r] += 1
    p += 1

def jmp(offset):
    global p
    p += int(offset)

def jie(r, offset):
    global p
    if registers[r] % 2 == 0:
        p += int(offset)
    else:
        p += 1

def jio(r, offset):
    global p
    if registers[r] == 1:
        p += int(offset)
    else:
        p += 1

instructions = {
    "hlf": hlf,
    "tpl": tpl,
    "inc": inc,
    "jmp": jmp,
    "jie": jie,
    "jio": jio,
}

program = [re.findall(r'([a-z]+|[+-][0-9]+)', row) for row in open('./input.txt')]

while p >= 0 and p < len(program):
    command, *params = program[p]
    instructions[command](*params)

print(registers["b"])
