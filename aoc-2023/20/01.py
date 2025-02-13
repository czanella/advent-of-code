LOW_PULSE = 0
HIGH_PULSE = 1

class FlipFlop:
  def __init__(self):
    self.on = False
    self.outputs = []

  def set_outputs(self, outputs):
    self.outputs = list(outputs)

  def add_input(self, input):
    pass

  def send_pulse(self, sender, pulse):
    if pulse == HIGH_PULSE:
      return []
    if not self.on:
      self.on = True
      return [(o, HIGH_PULSE) for o in self.outputs]
    else:
      self.on = False
      return [(o, LOW_PULSE) for o in self.outputs]

  @property
  def state(self):
    return (self.on,)


class Conjunction:
  def __init__(self):
    self.memory = {}
    self.outputs = []

  def set_outputs(self, outputs):
    self.outputs = list(outputs)

  def add_input(self, input):
    self.memory[input] = LOW_PULSE

  def send_pulse(self, sender, pulse):
    if sender not in self.memory:
      raise ValueError('Unknown input')
    self.memory[sender] = pulse
    output_pulse = LOW_PULSE if all(self.memory.values()) else HIGH_PULSE
    return [(o, output_pulse) for o in self.outputs]

  @property
  def state(self):
    return tuple(self.memory[o] for o in self.outputs)


class Broadcaster:
  def __init__(self):
    self.outputs = []

  def set_outputs(self, outputs):
    self.outputs = list(outputs)

  def add_input(self, input):
    pass

  def send_pulse(self, sender, pulse):
    return [(o, pulse) for o in self.outputs]

  @property
  def state(self):
    return tuple()

input = None
machine = {}
outputs_per_component = {}
for row in map(lambda r:r.strip(), open('./sample.txt')):
  name, outputs = row.split(' -> ')
  component = None
  if name == 'broadcaster':
    component = Broadcaster()
    input = component
  elif name[0] == '%':
    component = FlipFlop()
    name = name[1:]
  elif name[0] == '&':
    component = Conjunction()
    name = name[1:]
  else:
    raise ValueError('Unknown component', name)

  machine[name] = component
  outputs_per_component[name] = outputs.split(', ')

if not input:
  raise ValueError('broadcaster not found')

for component_name in machine:
  component = machine[component_name]
  component_outputs = [machine[o] for o in outputs_per_component[component_name]]
  component.set_outputs(component_outputs)
  for component_output in component_outputs:
    component_output.add_input(component)

def push_button():
  pass