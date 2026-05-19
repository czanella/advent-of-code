def replace_all(string, pattern, replacement):
    count = 0
    index = string.find(pattern)
    while index >= 0:
        string = string[:index] + replacement + string[index+len(pattern):]
        index = string.find(pattern)
        count += 1
    return string, count

rules = []
molecule = None

for row in open('./input.txt'):
    row = row.strip()
    if ' => ' in row:
        rules.append(row.split(' => '))
    elif len(row):
        molecule = row

rules.sort(key=lambda x:len(x[1]), reverse=True)

replaced = True
result = 0
while replaced:
    replaced = False
    for replacement, pattern in rules:
        molecule, count = replace_all(molecule, pattern=pattern, replacement=replacement)
        result += count
        if count > 0:
            replaced = True
print(result, molecule)
