def memory_size(s):
    result = 0
    i = 1
    while i < len(s) - 1:
        if s[i] == '\\':
            if s[i+1] == 'x':
                i += 4
            else:
                i += 2
        else:
            i += 1
        result += 1
    return result

print(sum(len(row.strip()) - memory_size(row.strip()) for row in open('./input.txt')))
