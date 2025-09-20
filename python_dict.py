dict_one = {1:"Sabbir", 2:"Abir", 3:"Adib", 1:[1,2,3,4,5]}
print(dict_one)


a=[1,2,3,4,5]
b=["Sabbir","Abir","Adib","Maruf","Rafiq"]

c=dict(zip(a,b))
print(c)


#dictionary comprehension

nums=list(range(1,11))

results={num:"Even" if num %2== 0 else "Odd" for num in nums}
print(results)