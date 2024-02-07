import re
import sys

WORD = re.compile(r'[a-z]+')
COMMAND = re.compile(r'[-=]')
NUMBER = re.compile(r'\d+')

class Lens:
  def __init__(self, label, focal=0):
    self.label = label
    self.focal = focal
  
  def __eq__(self, other):
    return self.label == other.label
  
  def __str__(self):
    return f'{self.label}: {self.focal}'


def hash_function(s):
  result = 0
  for char in s:
    result = (result + ord(char)) * 17 % 256
  return result


boxes = [[] for _ in range(256)]
operations = next(sys.stdin).strip().split(',')

for operation in operations:
  label = WORD.findall(operation)[0]
  command = COMMAND.findall(operation)[0]
  box_number = hash_function(label)
  
  if command == '=':
    focal = int(NUMBER.findall(operation)[0])
    new_lens = Lens(label, focal)
    try:
      lens_number = boxes[box_number].index(new_lens)
      boxes[box_number][lens_number] = new_lens
    except:
      boxes[box_number].append(new_lens)
  elif command == '-':
    try:
      lens_number = boxes[box_number].index(Lens(label))
      del boxes[box_number][lens_number]
    except:
      pass

result = 0
for box_number, box in enumerate(boxes):
  for lens_number, lens in enumerate(box):
    result += (box_number + 1) * (lens_number + 1) * lens.focal

print(result)
