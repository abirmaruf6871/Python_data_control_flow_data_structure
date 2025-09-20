#1-10
x=(1,2,3,4,5,6,7,8,9,10)
for item in x:
    print(item)

for i in range(1,11):
    print(i)

for j in range(101):
    print(f"Nasa is hacking {j}% completed")
print("Nasa has hacked successfully")



#list-comprehension
a=[1,2,3,4,5]

b=[i**2 if i%2==0 else i for i in a]
print(b)