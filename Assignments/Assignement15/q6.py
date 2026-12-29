from functools import reduce

num = [45,78,62,54,89,75,15,45,95,65,75,84,96,58]
result = reduce(lambda a,b : min(a,b),num)
print(result)