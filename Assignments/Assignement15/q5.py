from functools import reduce

num = [45,25,1,64,49,68,75,32,12]
result = reduce(lambda a,b : max(a,b),num)
print(result)