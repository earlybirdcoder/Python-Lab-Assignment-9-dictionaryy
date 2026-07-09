'''
1. Write a Python program and calculate the mean of the below dictionary. 
test_dict = {"A" : 6, "B" : 9, "C" : 5, "D" : 7, "E" : 4} 
Output: 6.2
'''

test_dict = {"A": 6, "B": 9, "C": 5, "D": 7, "E": 4}   # Creating a dictionary
total = 0                                     #Initializing a variable to store the sum
for key in test_dict:                   #using for loop to iterate through the dictionary
    total = total + test_dict[key]   #storing the value in total
mean = total / len(test_dict)       #Calculating the mean by dividing the total by the number of items

print(mean) #displaying the mean



#Output:6.2
