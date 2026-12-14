# file = open("files/test.txt", "r") # without exception handle
with open("files/test.txt", "r") as file: # with exception handle 
    content = file.readline()
    print(content)

# file.close() # with use korle file auto close hoy jay.

