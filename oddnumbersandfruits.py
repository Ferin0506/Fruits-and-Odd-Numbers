try:
    limit_odd=int(input("Please enter a number for the limit of odd numbers: "))
    odd_number= [x for x in range(limit_odd) if x%2 != 0]
    print(f"Odd numbers under the limit of {limit_odd}: ", odd_number)
except ValueError:
    print("Invalid Input")
    
##########################################################################################################

fruits=["apple", "banana", "mango", "kiwi", "dragonfruit"]
print("\nThe original fruit list is: ", fruits)
updated_fruits= [fruit.capitalize() for fruit in fruits]
print("Updated fruit list: ", updated_fruits)