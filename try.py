Python 3.8.2 (tags/v3.8.2:7b3ab59, Feb 25 2020, 23:03:10) [MSC v.1916 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> # Program to find common elements from two lists
# (Duplicates should appear only once in the output)

# Input lists
list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]

# Empty list to store common elements
common = []

# Check every element in list1
for element in list1:
    # If element exists in list2 and not already added to common list
    if element in list2 and element not in common:
        common.append(element)

# Display the result
print("Common elements:", common)
