import re

numbers = re.compile('\d')

print(
  sum(
    map(
      lambda l:int(l[0] + l[-1]),
      map(
        lambda l:numbers.findall(l),
        open('./input.txt'),
      )
    )
  )
)