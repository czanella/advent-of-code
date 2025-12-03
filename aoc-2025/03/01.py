def max_voltage(b):
  result = 0
  max_digit = b[-1]
  for i in range(len(b)-2, -1, -1):
    candidate = 10 * b[i] + max_digit
    result = max(result, candidate)
    max_digit = max(b[i], max_digit)

  return result


print(
  sum(
    map(
      max_voltage,
      map(
        lambda r:[int(d) for d in r.strip()],
        open('./input.txt'),
      ),
    ),
  ),
)
