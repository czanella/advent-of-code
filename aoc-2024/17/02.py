import re

def base_8(bits, size):
  return sum(a * 8 ** b for (a, b) in zip(bits, range(size - 1, -1, -1)))

class Program():
  def __init__(self, commands, A=0, B=0, C=0):
    self.commands = commands
    self.A = A
    self.B = B
    self.C = C
    self.p = 0

  def combo(self):
    if self.commands[self.p + 1] == 4:
      return self.A
    elif self.commands[self.p + 1] == 5:
      return self.B
    elif self.commands[self.p + 1] == 6:
      return self.C
    else:
      return self.commands[self.p + 1]
  
  def run(self, A):
    self.A = A
    self.p = 0
    while self.p < len(self.commands):
      if self.commands[self.p] == 0:
        self.A //= 2 ** self.combo()
        self.p += 2
      elif self.commands[self.p] == 1:
        self.B ^= self.commands[self.p + 1]
        self.p += 2
      elif self.commands[self.p] == 2:
        self.B = self.combo() % 8
        self.p += 2
      elif self.commands[self.p] == 3:
        if self.A != 0:
          self.p = self.commands[self.p + 1]
        else:
          self.p += 2
      elif self.commands[self.p] == 4:
        self.B ^= self.C
        self.p += 2
      elif self.commands[self.p] == 5:
        yield self.combo() % 8
        self.p += 2
      elif self.commands[self.p] == 6:
        self.B = self.A // 2 ** self.combo()
        self.p += 2
      elif self.commands[self.p] == 7:
        self.C = self.A // 2 ** self.combo()
        self.p += 2
      else:
        raise ValueError(f'Unknown command on position {self.p}')

  def find_solution(self):
    result_bits = len(self.commands) * [0]
    i = 0
    while i >= 0 and i < len(result_bits):
      result = base_8(result_bits, i + 1)
      # print(
      #   i,
      #   result_bits,
      #   result,
      #   list(self.run(result)),
      #   self.commands[-(i + 1):],
      # )
      if list(self.run(result)) == self.commands[-(i + 1):]:
        i += 1
      else:
        result_bits[i] += 1
        if result_bits[i] >= 8:
          result_bits[i] = 0
          i -= 1
          result_bits[i] += 1
    if i < 0:
      return None
    return base_8(result_bits, i)

input = open('./input.txt')

A = int(re.findall(r'\d+', input.readline())[0])
B = int(re.findall(r'\d+', input.readline())[0])
C = int(re.findall(r'\d+', input.readline())[0])
input.readline()
commands = [int(x) for x in re.findall(r'\d+', input.readline())]
input.close()

program = Program(commands, A, B, C)
result = program.find_solution()
print(result)
if result == None:
  print('Sorry, couldn\'t find the result')
else:
  print([*program.run(result)])

