'''
2.Write a Python script to concatenate the following dictionaries to create a new one.
Sample Dictionary : dic1={1:10, 2:20} dic2={3:30, 4:40} dic3={5:50,6:60}
 Expected Result : {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}
'''

dic1 = {1: 10, 2: 20}   #Creating the first dictionary
dic2 = {3: 30, 4: 40}   #Creating the second dictionary
dic3 = {5: 50, 6: 60}   #Creating the third dictionary
new_dict = {}                  #Creating an empty dictionary to store the result
new_dict.update(dic1)          #Adding all items from dic1
new_dict.update(dic2)          #Adding all items from dic2
new_dict.update(dic3)          #Adding all items from dic3

print("Concatenated Dictionary:", new_dict)   #Displaying the result




'''
output:
Concatenated Dictionary: {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}
'''
