num = [10,15,20,30,45,60]
result = list(filter(lambda a: a % 3 == 0 and a % 5 == 0,num))
print(result)