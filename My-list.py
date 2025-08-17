my_list = []
my_list = []   # empty list

my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

print(my_list)
my_list = [10, 20, 30, 40]  # current list

my_list.insert(1, 15)  # insert 15 at index 1

print(my_list)
my_list = [10, 15, 20, 30, 40]  # current list

my_list.extend([50, 60, 70])  # extend with another list

print(my_list)
my_list = [10, 15, 20, 30, 40, 50, 60, 70]  # current list

my_list.pop()  # removes the last element

print(my_list)
my_list = [10, 15, 20, 30, 40, 50, 60]  # current list

my_list.sort()  # sorts in ascending order

print(my_list)
my_list = [10, 15, 20, 30, 40, 50, 60]  # current list

index_of_30 = my_list.index(30)  # find index of 30

print("The index of 30 is:", index_of_30)
