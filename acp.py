test_dict = {'a': 1, 'b': 2, 'c': 1, 'd': 3, 'e': 1}
target_value = 1

# Convert dictionary values to a list and use count()
frequency = list(test_dict.values()).count(target_value)

print(f"The frequency of the value '{target_value}' is: {frequency}")
# Output: The frequency of the value '1' is: 3  