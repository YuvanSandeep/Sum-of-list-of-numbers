# creating list to make the thing we need to find the sum of.
numbers = [3,4,9,2,45,68,92,70,78,67,69,72,41,86,62,1,90]
# setting sum up
sum = 0
# this was a very inefficient way of adding them
# sum = numbers[0] + numbers[1] + numbers[2] + numbers[3] + numbers[4] + numbers[5] + numbers[6] + numbers[7] + numbers[8] + numbers[9] + numbers[10] + numbers[11] + numbers[12] + numbers[13] + numbers[14]#

# setting the sum back to 0
sum = 0
# finds the length of "numbers"
print (len(numbers))
# the more quicker way of adding them
for i in range(len(numbers)):
    # this keeps adding the numbers index until there are no more
    sum += numbers[i]
# printing the final answer
print (sum)