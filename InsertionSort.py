import random
# Decides list length
y = int(input("Enter list length."))

# Generates a list of 0-100 numbers with y data items 
items = [random.randint(0,100) for x in range(y)]

# Variable with length of list
length = len(items)

# Prints out list so we can see unsorted and then sorted
print (items)

# Loop to check each data item starting with the second (1)
for index in range (1, length):
    
    # Temporary variable created
    current = items[index]

    # Stores index of previous data item for comparison to the next
    index2 = index

    # Ensures swap only happens if previous item in the list is greater than the one being stored in current
    while (index2 > 0 and items [index2-1] > current):

        # Current data item is made the same as the previous
        items[index2] = items [index2-1]

        # Decreases index2 by 1 so the next loop points to the correct value
        index2 = index2 - 1
        
    # Puts current in index2
    items[index2] = current

# Outputs sorted list
print (items)
