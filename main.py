from mnemonic import Mnemonic

mnemo = Mnemonic("english")

amount = int(input("Nhập số lượng:"))

with open("seeds.txt", "w") as f:
    for _ in range(amount):
        seed = mnemo.generate(strength=128)
        f.write(seed + "\n")