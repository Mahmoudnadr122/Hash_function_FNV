# str -hash function--> hash value to store it in hash table has a one to one relation -> map in maths 
def hashing_it (str_input):
    data = str_input.encode('ascii')
    offest_basies = 2166136261
    FNVPrime = 16777619 
    hash_it = offest_basies
    for i in range(len(data)):
        hash_it = hash_it ^ data[i] 
        hash_it = hash_it * FNVPrime
    print(str_input + ", " + str(hash_it) + ", " + hex(hash_it))
    return hash_it