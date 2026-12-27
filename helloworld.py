text = "Hello World"
binary = " ".join(f"{c:08b}" for c in text.encode("utf-8"))
print(binary)
