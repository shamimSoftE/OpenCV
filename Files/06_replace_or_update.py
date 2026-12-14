with open("files/demo.txt", "r") as file:
    content = file.read()
    content = content.replace("Now I also also know Python", 'I know')
with open("files/demo.txt", "w") as file:
    file.write(content)
    print(content)  

  

