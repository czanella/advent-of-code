from hashlib import md5

for key in open('./input.txt'):
    n = 0
    hash = ''
    while not hash.startswith('000000'):
        n += 1
        hash = md5((key + str(n)).encode('utf-8')).hexdigest()
    print(hash)
    print(n)
