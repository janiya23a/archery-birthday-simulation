p_different = 1
for i in range(23):
    p_different = p_different * (365 - i) / 365
print("All different:", p_different)
print("At least one shared:", 1 - p_different)
