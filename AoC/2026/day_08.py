

with open("i_08","r") as file : 
    seed = file.readline()
    start = file.readline()
    length = file.readline()

    seed = seed.strip("Seed: ").strip("\n")
    start = int(start.strip("Password start: ").strip("\n"))
    length = int(length.strip("Password length: ").strip("\n"))
    i = 1
    while len(seed) < start + length :
        append = seed[i - 1:2*i - 1]
        for c in reversed(append) :
            seed += c
        i += 1

print(seed[start - 1:start - 1 + length])


with open("i_08_p","r") as file : 
    seed = file.readline()
    start = file.readline()
    length = file.readline()

    seed = seed.strip("Seed: ").strip("\n")
    start = int(start.strip("Password start: ").strip("\n")) + 100000000000000
    length = int(length.strip("Password length: ").strip("\n"))
    # print(seed, start, length)
    i = 1
    while len(seed) < start + length :
        append = seed[i - 1:2*i - 1]
        for c in reversed(append) :
            seed += c
        i += 1
        # print(len(seed))

print(seed[start - 1:start - 1 + length])