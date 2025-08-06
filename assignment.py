my_list=[]

#adding items to and empty list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

#adding item at second position
my_list[1]=15

#extending list with a list
my_list.extend([50,60,70])

#removing the last item from list
my_list.pop(-1)

#sorting list in ascending order
my_list.sort()

#finding index of a value in list
index_of_30=my_list.index(30)
print(f"The index of 30 is {index_of_30}")