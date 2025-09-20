a="This is Abir Ahmed"
print(a)
print(type(a))

b="Abir"
print(a[-1])
print(b[-1])


#methods in string

print(a.title())
print(a.count("a"))

x=a.replace("Abir","Maruf")
print(x)


#string format

d=input("Enter your name: ")
txt="My name is {}".format(d)
print(txt)

f_name="Adib"
l_name="Ahmed"

full_name="My name is {l_name} {f_name}".format(f_name=f_name,l_name=l_name)
print(full_name)

#f string

name="Abir"
age=23  
txt=f"My name is {name}. I am {age} years old."
print(txt)