my_friends=['Manish','Amardeep','Rohit',"Vinay", "Vishal"]
print(my_friends[1])
print(my_friends[-1])  # strat from end
print(my_friends[1:])   # from index 1
print(my_friends[1:3])

# checking items
existing='Rohit' in my_friends
print(existing)
does_existing="Managal" in my_friends
print(does_existing)

digit_list=[3,2,1,5,6]

#adding one list to another list
my_friends.extend(digit_list)
print(my_friends)

#appending element in list
my_friends.append("Atharva")
print(my_friends)
my_friends.append("Yudhav")
print(my_friends)

#remove element from list
my_friends.remove("Manish")
print(my_friends)

#Reverse list

print(my_friends.reverse())
