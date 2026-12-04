names = []
for _ in range (3):
    name = input("What's Your Name ?")
    names.append(name)

for name in sorted(names):
    print(name)