import read
import write
import operations

options="""
     +================================================+
     |                                                |
     | +--------------------------------------------+ |
     | |        1. Display the Lands.               | |
     | |        2. Rent Land.                       | |
     | |        3. Return the rented land.          | |
     | |        4. Exit the program.                | |
     | +--------------------------------------------+ |
     |                                                |
     +================================================+
"""

# Function to display the table of available lands
def display_table():
    '''
    This method display land details.
    input: none
    return: none
    '''
     # Retrieve the list of lands from the data file
    valuelist = read.read_Jagga("Real_state.txt")
    
    print("List of available land in our company")
    print("""+----+-------------+---------------+------------+--------------+-------------+---------------+""")
    print("""|S.N |Kitta Number | City/District | Land Faced | Area of land | Price (NRs) | Availability  |""")
    print("""+----+-------------+---------------+------------+--------------+-------------+---------------+""")#printing in tabular form
    # Iterate through the list of lands and print each land's information in tabular form
    a = 0
    for i in valuelist:
        a +=1
        print(f"""|{a:<4}| {i[0]:<12}| {i[1]:<14}| {i[2]:<11}|{i[3]:<14}| {i[4]:<12}| {i[5]:<14}|""")

    print("""----------------------------------------------------------------------------------------------""")



BrandName=f"""
            
              ---Dalal Property Nepal---                        
              Badkhola-03, Syangja Nepal
    """


print(BrandName)



i = True
while (i):
    try:
        print(options)
        # Get user choice
        choice_num = int(input("Enter the number that you want to choose:>> "))

        # Perform actions based on user choice
        if choice_num == 1:
            display_table()

        elif choice_num == 2:
            display_table()
            operations.rent_land()

        elif choice_num == 3:
            display_table()
            operations.return_land()
            continue

        elif choice_num == 4:
            print("\n =======(^_^) THANKYOU FOR VISITING US (^_^)=======")
            print(BrandName)

            break
           
        else:
            print("\n ==========Choose the correct Options==========")
        
    except ValueError:
        print(BrandName)
        print("\n ### Please enter a valid number for your choice. ###")

