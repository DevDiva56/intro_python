#Ask User for their name
name = input("What's your name?" )

#Ask user for their age
age = input ("What's your age?" )

#Ask User for their favorite food
food = input ("What's your favorite food?" )

#Ask User for their dream job
job = input ("What's your dream job?" )

#Remove whitespace from str

name =name.strip()
age = age.strip()
food = food.strip()
job = job.strip()

#Capitalize 
name= name.upper()
food = food.capitalize()
job = job.capitalize()

#output

print(f"Hello, {name}!")
print(f"You are {age} years old.")
print(f"Your favorite food is {food}.")
print(f"Your dream job is {job}.")

 