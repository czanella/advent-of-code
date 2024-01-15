import re
import sys

numbers = re.compile('\d')

print(
  sum(
    map(
      lambda l:int(l[0] + l[-1]),
      map(
        lambda l:numbers.findall(l),
        sys.stdin,
      )
    )
  )
)