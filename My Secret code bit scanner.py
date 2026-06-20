secret_code=123
access_key=444

def bits(n, width=4):
    return format (n & ((1 << width)-1), f'0{width}b')

#part 1: Bits and Binary
print("=== Bit Explorer ===")
print("secret_code=", secret_code, "->", bits(secret_code))
print("access_key=", access_key, "->", bits(access_key))
print()

#part 2: And and OR
print("AND secret_code & access_code =", secret_code & access_key,    "->", bits(secret_code & access_key)) #both 1=1
print("OR secret_code | access_key =", secret_code | access_key,    "->", bits(secret_code | access_key)) #either 1=1
print()

#part 3: NOT and XOR
print("NOT ~secret_code =", ~secret_code & 0xFF,   "->", bits(~secret_code, 8)) #flip all bits
print("XOR secret_code ^ access_key =", secret_code ^ access_key,  "->", bits(secret_code ^ access_key)) #different=1
print()

#part 4: Left Shift and Right Shift
print("LEFT secret_code << 1 =", secret_code << 1, " (secret_code x 2)") 
print("RIGHT secret_code >> 1 =", secret_code >> 1, " (secret_code / 2) ")
print()

#part 5: Odd or Even with XOR
print("Odd or Even:")
for n in [7, 10, 15, 4]:
    result = "Even" if n ^ 1 == n + 1 else "Odd"
    print(n, "->", result)
print()

#part 6: Count Bits
def count_bits(n):
    count=0
    while n:
        count +=1
        n >>= 1
    return count
print("Bit count:")
for n in [secret_code, access_key, 255]:
    print(n, "->", count_bits(n), "bits |", bits(n, count_bits(n)))