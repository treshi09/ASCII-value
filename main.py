print("ASCII Value Checker")

char = input("Enter a letter or character: ")

if len(char) == 1:
    ascii_value = ord(char)
    print(f"The ASCII value of '{char}' is {ascii_value}.")
else:
    print("Please enter only one character at a time.")