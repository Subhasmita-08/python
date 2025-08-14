def remove_duplicates():
    
    n = int(input("Enter the number of elements: "))
    
 
    numbers = []
    

    print(f"Enter {n} numbers:")
    for _ in range(n):
        num = int(input())
        numbers.append(num)
    
   
    unique_numbers = list(set(numbers))
    
 
    print("\nUnique numbers:")
    for number in unique_numbers:
        print(number)


remove_duplicates()
