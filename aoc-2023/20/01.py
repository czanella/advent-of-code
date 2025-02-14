LOW_PULSE = 0
HIGH_PULSE = 1

class Module:
  def __init__(self):
    self.outputs = []

  def add_output(self, output):
    self.outputs.append(output)

  def add_input(self, input):
    pass

  def send_pulse(self, pulse_source, pulse):
    return [(self, o, pulse) for o in self.outputs]

  @property
  def state(self):
    return tuple()


class FlipFlop(Module):
  def __init__(self):
    super().__init__()
    self.on = False

  def send_pulse(self, pulse_source, pulse):
    if pulse == HIGH_PULSE:
      return []
    if not self.on:
      self.on = True
      return super().send_pulse(pulse_source, HIGH_PULSE)
    else:
      self.on = False
      return super().send_pulse(pulse_source, LOW_PULSE)

  @property
  def state(self):
    return (self.on,)


class Conjunction(Module):
  def __init__(self):
    super().__init__()
    self.memory = {}

  def add_input(self, input):
    self.memory[input] = LOW_PULSE

  def send_pulse(self, pulse_source, pulse):
    if pulse_source not in self.memory:
      raise ValueError('Unknown input')
    self.memory[pulse_source] = pulse
    output_pulse = LOW_PULSE if all(self.memory.values()) else HIGH_PULSE
    return super().send_pulse(pulse_source, output_pulse)

  @property
  def state(self):
    return tuple(self.memory[o] for o in self.outputs)


machine = {}
outputs_per_component = {}
for row in map(lambda r:r.strip(), open('./input.txt')):
  name, outputs = row.split(' -> ')
  component = None
  if name[0] == '%':
    component = FlipFlop()
    name = name[1:]
  elif name[0] == '&':
    component = Conjunction()
    name = name[1:]
  else:
    component = Module()

  machine[name] = component
  outputs_per_component[name] = outputs.split(', ')
  for output_name in outputs_per_component[name]:
    if output_name not in machine:
      machine[output_name] = Module()
      outputs_per_component[output_name] = []

if not machine['broadcaster']:
  raise ValueError('broadcaster not found')

for component_name in machine:
  component = machine[component_name]
  component_outputs = [machine[o] for o in outputs_per_component[component_name]]
  for component_output in component_outputs:
    component.add_output(component_output)
    component_output.add_input(component)

def push_button():
  count = [0, 0]
  queue = [(None, machine['broadcaster'], LOW_PULSE)]
  while queue:
    from_component, to_component, pulse = queue.pop(0)
    count[pulse] += 1
    queue += to_component.send_pulse(from_component, pulse)

  return count

result = [0, 0]
for _ in range(1000):
  low_count, high_count = push_button()
  result[0] += low_count
  result[1] += high_count

print(result[0] * result[1])
