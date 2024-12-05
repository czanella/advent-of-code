from collections import defaultdict

class BinaryTree:
  def __init__(self, value):
    self.value = value
    self.left = None
    self.right = None

  def add_child(self, node, rules):
    if node.value in rules[self.value]:
      if self.left:
        self.left.add_child(node, rules)
      else:
        self.left = node
    else:
      if self.right:
        self.right.add_child(node, rules)
      else:
        self.right = node

  def values(self):
    if self.left:
      yield from self.left.values()
    yield self.value
    if self.right:
      yield from self.right.values()


def is_update_valid(update, rules):
  past = set()
  for n in update:
    if rules[n] & past:
      return False
    past.add(n)

  return True

rules = defaultdict(lambda:set())
updates = []

parsing_rules = True
for row in open('./input.txt'):
  row = row.strip()
  if not row:
    parsing_rules = False
  elif parsing_rules:
    a, b = map(int, row.split('|'))
    rules[a].add(b)
  else:
    updates.append(list(map(int, row.split(','))))

result = 0
for update in updates:
  if is_update_valid(update, rules):
    continue
  tree = BinaryTree(update[0])
  for n in update[1:]:
    tree.add_child(BinaryTree(n), rules)
  values = list(tree.values())
  result += values[len(values) // 2]

print(result)
