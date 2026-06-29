
while True:
    try:
        # Ask the user for a number
        number = int(input("Enter a number from 1 to 10: "))

        # Checking if the number is within 1 -10  
        if 1 <= number <=10:
            break  # Exit the loop 
        else:
            print("Please enter a number between 1 and 10.")

    #  To handle non-numeric input
    except ValueError:
        print("Invalid input. Please enter a number.")

# Print numbers from 1 to the user's number
for i in range(1, number + 1):
    print(i)
