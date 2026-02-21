#Optimitzing performance
# Time completexity measures how the execution  time of the algorithm scales with the size of the input
#Common complexity cases
# 1. O(1): Constant Time
# 2.  O(2): Linear time
# 3. O(n^2): Quadratic time

#O(n) Linear Time
#for i in range(n):
#   print(i)

#O(n^2) Quadratic Time
# for i in range(n):
#   for j in range(n):
#       print(i,j)

# Profilling Code: Process that helps identify which part of the program takes the most time to execute.

# import timeit
# code = """
# result = [x**2 for x in range(1000)]
# """
# print(timeit.timeit(code,number=1000))

#cprofile

# import cProfile
# def slow_function():
#     result = []
#     for i in range (1000):
#         result.append(i**2)
#     return result
# cProfile.run("slow_function()")

#bubble sort
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0,n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]

        return arr