
import read
import write
import datetime

kitta_numbers = []
city_district = []
land_faced = []
anna = []
rent_charges = []
total_amounts = []
months = []
returned_months = []
rented_for = 0
returned_in = 0


# Function to handle renting land
def rent_land():
    '''
    This method asks for credentials and validate them, update the status of the land rented and generate invoice.
    input: none
    return: 0 / none
    '''
    vat = 0.0
    grand_total = 0.0

    # Read data from file
    data = read.read_Jagga("Real_state.txt")

    # List to keep track of rented kitta numbers
    rented_Kitta_numbers = []
    today = datetime.date.today()

    # Loop until valid input is received
    while True:
        while True:
            try:
                kitta_number = int(input("Enter the Kitta Number: "))
                if kitta_number <= 0:
                    print("Invalid Kitta number. Please enter a positive number.")
                    continue
                break
            except ValueError:
                print("Invalid input. Please enter a valid integer for Kitta Number.")

        # Check if kitta number is already rented
        if kitta_number in rented_Kitta_numbers:
            print(f"Kitta number {kitta_number} is already rented. Please enter a different Kitta number.")
        else:
            kitta_number_available = False

            # Iterate through data to find the kitta number
            for i in range(len(data)):
                if int(data[i][0]) == kitta_number:
                    if data[i][-1] == "Available":
                        kitta_number_available = True
                        kitta_numbers.append(kitta_number)

                        while True:
                            try:
                                client_name = input("Enter your name: ")
                                if client_name.isalpha():
                                    break
                                else:
                                    print("Invalid Name. Please enter your name as a String.")
                            except ValueError:
                                print("Invalid input. Please enter your name as a String.")

                        client_address = input("Enter your address: ")

                        while True:
                            try:
                                mobile = int(input("Enter your phone number (10 digits): "))
                                if len(str(mobile)) == 10:
                                    break
                                else:
                                    print("Invalid phone number. Please enter 10 digits.")
                            except ValueError:
                                print("Invalid input. Please enter a valid phone number (digits only).")

                        while True:
                            try:
                                month = int(input("Enter the duration of rent (in months): "))
                                if month > 24:
                                    print(
                                        "The rent duration cannot exceed 24 months. Please enter a valid duration:"
                                    )
                                    continue
                                else:
                                    months.append(month)
                                    break
                            except ValueError:
                                print("Invalid input. Please enter a positive integer:")

                        # Append city district, land faced, and anna to respective lists
                        city_district.append(data[i][1])
                        land_faced.append(data[i][2])
                        anna.append(data[i][3])

                        # Ensure all lists have the same length as kitta_numbers
                        max_length = max(len(list_) for list_ in [city_district, land_faced, anna, months])
                        for list_ in [city_district, land_faced, anna]:
                            while len(list_) < max_length:
                                list_.append(None)

                        try:
                            total_amounts.append(int(data[i][4]))
                            vat = float(total_amounts[-1] * 0.13)
                            grand_total = float(total_amounts[-1] + vat)
                        except:
                            pass

                        choice = input("Do you want to continue? (y/n): ")
                        if choice.lower() == 'y':
                            rent_land()  # Recursive call to continue renting
                            return 0

                        # Print rent invoice and update land details
                        print(
                            write.generate_rent_invoice(
                                today, kitta_numbers, client_name, client_address, mobile, city_district,
                                land_faced, anna, months, total_amounts, vat, grand_total
                            )
                        )
                        write.updateLand(kitta_numbers)

                        # Handle unavailable kitta number
            if not kitta_number_available:
                print(f"Kitta number {kitta_number} is not available. Please enter another available kitta number.")
                continue

            # Exit loop if all conditions are met
        break

 


# Function to handle return land
def return_land():
    '''
    This method asks for credentials and validate them, update the status of the land rented and generate invoice.
    input: none
    return: 0 / none
    '''
    # Read data from file
    data = read.read_Jagga("Real_state.txt")
    today = datetime.date.today()
    

    
     # Loop until valid input is received
    while (True):
        kitta_number = int(input("Enter the Kitta Number: "))
         # Validate kitta number
        if kitta_number <= 0:
            print("Invalid Kitta number. Please enter a positive number.")
            continue
        else:
            kitta_number_available = False
             # Iterate through data to find the kitta number
            for i in range(len(data)):
                if int(data[i][0]) == kitta_number:
                     # Check if kitta number is not available
                    if data[i][-1] == "Not Available":
                        kitta_number_available = True

                        # Append kitta number to the list of rented kitta numbers
                        kitta_numbers.append(kitta_number)
                        while True:
                            try:
                                client_name = (input("Enter your name: "))
                                if client_name.isalpha():
                                    break  
                                else:
                                    print("Invalid Name. Please enter your name as a String.")
                            except ValueError:
                                print("Invalid input. Please enter your name as a String.")
                        


                        client_address = input("Enter your address: ")

                        while True:
                            try:
                                mobile = int(input("Enter your phone number (10 digits): "))
                                if len(str(mobile)) == 10:
                                    break  
                                else:
                                    print("Invalid phone number. Please enter 10 digits.")
                            except ValueError:
                                print("Invalid input. Please enter a valid phone number (digits only).")


                        while True:
                            try:
                                rented_for = int(input("Enter the duration of rent for(in months): "))
                                if rented_for > 24:
                                    print("The rent duration cannot exceed 24 months. Please enter a valid duration:")
                                    continue  
                                else:
                                    months.append(rented_for)
                                    break 
                            except ValueError:
                                print("Invalid input. Please enter a positive integer:")
                        
                        while True:
                            try:
                                returned_in = int(input("Enter the duration of returned in (in months): "))
                                if returned_in > 24:
                                    print("The rent duration cannot exceed 24 months. Please enter a valid duration:")
                                    continue  
                                else:
                                    returned_months.append(returned_in)
                                    break 
                            except ValueError:
                                print("Invalid input. Please enter a positive integer:")


                         # Append city district, land faced, and anna to respective lists
                        city_district.append(data[i][1])
                        land_faced.append(data[i][2])
                        anna.append(data[i][3])
                        
                    
                        j = 0
                        # Iterate through the data to find the corresponding kitta number
                        for i in range(len(data)):
                             # Check if the current data entry matches the kitta number
                            if data[i][0] == str(kitta_number):
                                if j < 2:
                                     # Calculate the total amount for the current kitta number and duration
                                    total_amounts.append(int(data[i][4]) * months[j])
                                  # Increment j to move to the next duration   
                                j += 1
                            
                        
                            
                        choice = input("Do you want to continue? (y/n): ")
                        if choice.lower() == 'y':
                                # Recursive call to continue returning
                                return_land() 
                                 # Exit the function
                                return 0
                                    

                                
                        # today, kitta_numbers, client_name, client_address, mobile, city_district, land_faced, anna, 
                                            
                        print(write.generate_return_invoice(today, kitta_numbers, client_name, client_address, mobile, city_district, land_faced, anna, 
                                                months, returned_months, total_amounts))
                        
                        write.updateLand(kitta_numbers)
                
            if not kitta_number_available:
                print(f"Kitta number {kitta_number} is not available. Please enter another available kitta number.")
                continue
        # Exit loop if all conditions are met    
        break


