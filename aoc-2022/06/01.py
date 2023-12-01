buffer = []
for i, c in enumerate(open(0).readline().strip()):
  buffer.append(c)
  if len(buffer) > 4:
    buffer = buffer[-4:]
  if len(buffer) == 4 and len(set(buffer)) == 4:
    print(i+1)
    break
