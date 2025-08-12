import datetime
import read
import os



def generate_rent_invoice(today,kitta_numbers, client_name, client_address, mobile, city_district, land_faced, anna, 
                                           months, total_amounts, vat, grand_total):
    '''
    This method takes details as parameters and generate invoice.
    input:  today --> Date
            kitta_numbers, client_name, client_address, city_district, land_faced, anna, months, total_amounts --> list
            mobile --> int
            vat --> float
            grand_total --> float
    return: str
    '''
    
    date=str(today)
    date=date.replace("-","/")
    invoice1=f"""

+===========================================================================================================+
|                                         ---Dalal Property Nepal---                         MOB:9846059898 |
|                                          Badkhola-03, Syangja Nepal                                       |
+===========================================================================================================+
|           Name: {client_name:<15}                                                                           |
|           Address: {client_address:<10}                                                                             |
|           Phone: {mobile:<10}                                                                               |
|           Date: {date}                                                                                |
+===========================================================================================================+
|Kitta Number    |  City/District |  Land Faced    |  Area (in annas)|  Rental Period      |    Amount      |
+===========================================================================================================+
"""
    invoice2=""
    
   

    last_total = 0.0
    for i in range(len(kitta_numbers)):
        
        last_total = last_total+ total_amounts[i]
        vat = last_total *0.13
        grand_total = last_total + vat


    for i in range(len(kitta_numbers)):
     invoice2+=f"""|{kitta_numbers[i]:<14}  |  {city_district[i]:<14}|  {land_faced[i]:<14}|  {anna[i]:<14} | {months[i]:<20}|  {total_amounts[i]:<20}|
 """
    invoice3=f"""+==========================================================================================================+
|                                                                          Total Amount: {last_total:<10}         |                         
|                                                                          Vat (13%): {vat:<15}       |                         
|                                                                          Grand Total: {grand_total:<16}    |                          
+===========================================================================================================+
     """
 

# Combine header, body, and footer to form the complete invoice
    invoice_content = invoice1 + invoice2 + invoice3
    date = str(today)
    date = date.replace("-","/")

 # Prepare file path for saving the invoice
    invoice_file = f"Rent_invoices/{client_name}_{date}.txt"
    directory = os.path.dirname(invoice_file)
    # Create directory if it doesn't exist
    if not os.path.exists(directory):
        os.makedirs(directory, exist_ok=True)

 # Write the invoice content to the file
    with open(invoice_file, "w") as file:
        file.write(invoice_content)
    

    # Print a message indicating that the return invoice is generated
    print(f"Rent Invoice generated: {invoice_file}")
    
     # Return the generated invoice content
    return invoice_content




# Function to generate a return invoice
def generate_return_invoice(today, kitta_numbers, client_name, client_address, mobile, city_district, land_faced, anna, 
                                            rented_for, returned_in, total_amount):
    '''
    This method takes details as parameters and generate invoice.
    input:  today --> Date
            kitta_numbers, client_name, client_address, city_district, land_faced, anna, rented_for, returned_in, total_amounts --> list
            mobile --> int
    return: str
    '''
    
    # Convert today's date to string format
    date=str(today)
    date=date.replace("-","/")

     # Construct the header of the invoice
    invoice1=f"""

+========================================================================================================================================+
|                                         ---Dalal Property Nepal---                         MOB:9846059898                              |
|                                          Badkhola-03, Syangja Nepal                                                                    |
+========================================================================================================================================+
|           Name: {client_name:<15}                                                                                                        |
|           Address: {client_address:<10}                                                                                                          |
|           Phone: {mobile:<10}                                                                                                            |
|           Date: {date}                                                                                                             |
+========================================================================================================================================+
|Kitta Number  |  City/District  |  Land Faced |  Area (in annas)    |  Rental for (months)     | Returned in  (Months)    |  Amount     |
+========================================================================================================================================+
"""
    invoice2=""
    # Iterate through each rented kitta number
    for i in range(len(kitta_numbers)):
        # Initialize variables for calculating fine amount
        return_amount = 0
        return_amount = int(total_amount[i]) * int(rented_for[i]) + return_amount
        months_delayed = int(returned_in[i]) - int(rented_for[i])
        fine_amount = 0.0
         # Calculate fine amount based on the delay
        if months_delayed > 2:
            fine_amount =  (total_amount[i]) * 0.04
        elif months_delayed > 5:
            fine_amount = (total_amount[i]) * 0.13
        elif months_delayed > 10:
            fine_amount = (total_amount[i]) * 0.50
        else:
            fine_amount = 0.0
            break


     # while also accumulating the total amount for all kitta numbers  
    last_total = 0.0
    for i in range(len(kitta_numbers)):
        last_total = last_total + total_amount[i]
         # Calculate fine amount as 25% of the total amount
        fine_amount = total_amount[i]*0.25
         # Calculate grand total including fine amount
        grand_total = total_amount[i] + fine_amount
        
        
    
# Construct the body of the invoice with details for each rented kitta number
    for i in range(len(kitta_numbers)):
        invoice2+=f"""|{kitta_numbers[i]:<14}|  {city_district[i]:<14} |{land_faced[i]:<14}|{anna[i]:<14}       | {rented_for[i]:<20}     | {returned_in[i]:<20}    | {total_amount[i]:<10}|
 """
    invoice3=f"""+=======================================================================================================================================+
|                                                                                                           Total Amount: {last_total:<10}     |                         
|                                                                                                           Fine amount : {fine_amount:<15}|                         
|                                                                                                           Grand Total: {grand_total:<16}|                          
+========================================================================================================================================+
     """
 

 # Combine header, body, and footer to form the complete invoice
    invoice = invoice1 + invoice2 + invoice3
    date = str(today)
    date = date.replace("-","/")

   # Prepare file path for saving the invoice
    invoice_file = f"Return invoices/{client_name}/{today.year}/{today.month}/{today.day}.txt"
    directory = os.path.dirname(invoice_file)
     # Create directory if it doesn't exist
    if not os.path.exists(directory):
        os.makedirs(directory, exist_ok=True)

 # Write the invoice content to the file
    file = open(f"{invoice_file}", "w")
    file.write(invoice)
    file.close()
    # Print a message indicating that the return invoice is generated
    print(f"Return Invoice generated: {invoice_file}")
     # Return the generated invoice content
    return invoice



# Function to update land availability status
def updateLand(kitta_number):
     # Read the current land list
    landList = read.read_Jagga()
    updatedFile = ""
     # Iterate through each land entry
    for j in range(len(landList)):
        for i in range(len(kitta_number)):
             # Check if the current kitta number matches any entry in the land list
            if str(kitta_number[i]) == landList[j][0]:
                 # Update the availability status of the land
                if landList[j][5] == "Available":
                    landList[j][5] = "Not Available"
                else:
                    landList[j][5] = "Available"
 # Reconstruct the updated land list
    for row in landList:
        line = ",".join(row) + "\n"
        updatedFile += line
 # Write the updated land list to the file
    updateFile = open("Real_state.txt", "w")
    updateFile.write(updatedFile)
    updateFile.close()


