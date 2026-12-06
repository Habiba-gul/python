# # # python documentation syntax
# # print(*object, sep='', end='\n',")
# # f is basiclly a format string  that tells the to actually format stuff in the string in the special way.

# day=input("what dy is today?")
# print(f"today is {day}") 

#  how to remove white spaces??
# the strip() function

# how to capitlize ?
# xyz.capitalized()
# or if you wt title like capitalization
#xyz.title


day=input("what day is today?")

day=day.strip()
#day=day.capitalize()
day=day.title()
print(f"today is {day}")
#we cn also use split() to call just by first name 
name=input("what's your name")
first,last=name.split(" ")
print(f"hii {first}")