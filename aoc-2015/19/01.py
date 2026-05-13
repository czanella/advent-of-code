replacements = []
molecule = None

for row in open('./input.txt'):
    row = row.strip()
    if ' => ' in row:
        replacements.append(row.split(' => '))
    elif len(row):
        molecule = row

def generate_molecules(molecule, pattern, replace):
    start = 0
    index = molecule.find(pattern, start)
    while index >= 0:
        yield molecule[:index] + replace + molecule[index+len(pattern):]
        start = index + 1
        index = molecule.find(pattern, start)

results = set()
for pattern, replace in replacements:
    for new_molecule in generate_molecules(molecule, pattern, replace):
        results.add(new_molecule)

print(len(results))
