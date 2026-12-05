text = "  Hello, World!  "
print(text.upper())    # "  HELLO, WORLD!  "
print(text.lower())    # "  hello, world!  "
print(text.strip())    # "Hello, World!"
print(text.replace("World", "Python"))  # "  Hello, Python!  "
print(text.split(",")) # ["  Hello", " World!  "]

text = "Hello123"
print(text.isalpha())  # False
print(text.isdigit())  # False
print(text.isalnum())  # True
print("123".isdigit())  # True: every character is a digit