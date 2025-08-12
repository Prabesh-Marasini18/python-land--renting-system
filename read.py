def read_Jagga(path="Real_state.txt"):
    """Method reads data file and returns 2d list 
    input: file path: str
    returns: list of list"""

    file = open(path)
    data = file.readlines()
    # Initialize an empty 2D list to store the data
    list2D = []



    for i in range(len(data)):
         # Clean the row by stripping whitespace and splitting by comma
         rowCleaned =  data[i].strip().split(",")
         list2D.append(rowCleaned)
         file.close()

    # Return the 2D list containing the file contents
    return list2D


