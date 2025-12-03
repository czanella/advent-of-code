def max_voltage(b, max_size):
  cache = {}

  def inner(start, size):
    if size == 0:
      return 0
    key = (start, size)
    if key not in cache:
      candidates = [b[start] * 10 ** (size - 1) + inner(start + 1, size - 1)]
      if start < len(b) - size:
        candidates.append(inner(start + 1, size))
      cache[key] = max(candidates)
    return cache[key]

  return inner(0, max_size)

print(
  sum(
    map(
      lambda x: max_voltage(x, 12),
      map(
        lambda r:[int(d) for d in r.strip()],
        open('./input.txt'),
      ),
    ),
  ),
)
