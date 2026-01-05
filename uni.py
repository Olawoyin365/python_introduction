print("This program converts unicode to character\n")
message = ""
message = (input("Enter sequence to convert: ")).split()
print("Here's the character rerpresentation of{};\n".format(message))
for i in message:
    message = int(message)
    print(chr(i), end = " ")
