
first_name='Sanjay'
age=32
is_married=True
skills=['Java',"Spring Boot",'Microservices']
# setting variable details to JSON
profile_info={
    "name": first_name,
    "age": age,
    "skills": skills,
    "is_married": is_married
}

#printing variables
print(profile_info)
print(len(first_name))
print(first_name[0])
#or
print(first_name.index("S"))


#Declearing multiple value in single line
first_name, age, is_married='Sanjay',32,True
print(first_name,age,is_married)
print('first name',first_name)
print('age',age)