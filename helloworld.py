text = "Hello World"

num = list(text.encode("utf-8"))
binary = " ".join(f"{c:08b}" for c in num)
txt = bytes(int(b, 2) for b in binary.split()).decode('utf-8')

print("-----------------------------------------------------")
print(num)

print("-----------------------------------------------------")
print(binary)

print("-----------------------------------------------------")
print(txt)

print("-----------------------------------------------------")
print(f"character: {len(text)}\nbytes: {len(text.encode('utf-8'))}")
