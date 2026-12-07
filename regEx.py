import re
m = re.search(r"\d+", "Order 42")
print(m.group())    # '42'
print(m.groups())   # ()   ← empty tuple
