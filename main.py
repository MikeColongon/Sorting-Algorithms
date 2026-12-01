name = "Mike Brenon Colongon"

name = name.upper().replace(" ", "")

unsorted_array = []

for letter in name:
    if letter not in unsorted_array:
        unsorted_array.append(letter)

sorted_array = unsorted_array.copy()

print("Full Name: Mike Brenon Colongon")
print("Unsorted Array:", unsorted_array)

n = len(sorted_array)

for i in range(n):
    for j in range(n - i - 1):
        if sorted_array[j] > sorted_array[j + 1]:
            temp = sorted_array[j]
            sorted_array[j] = sorted_array[j + 1]
            sorted_array[j + 1] = temp

print("Sorted Array:", sorted_array)