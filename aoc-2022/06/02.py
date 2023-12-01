marker_size = 14
buffer = []
for i, c in enumerate(open(0).readline().strip()):
  buffer.append(c)
  if len(buffer) > marker_size:
    buffer = buffer[-marker_size:]
  if len(buffer) == marker_size and len(set(buffer)) == marker_size:
    print(i+1)
    break
