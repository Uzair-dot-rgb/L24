dict = {"a": 1, "b": 2, "c": 3, "d": 4, "e": 5, "f":2}
k = 2
count = 0
for key, value in dict.items():
    if value == k:
        count += 1
print("The number of frequency of 2 is:", count)
