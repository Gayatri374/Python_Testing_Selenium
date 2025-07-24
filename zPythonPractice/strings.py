# String Length

a='Gayatri Balkrishna Potadar'
print(len(a))


print('Balkrishna ' in a)
print('Gayatri' not in a)

if 'Bal' in a:
    print('Yes')
else:
    print('No')


# Slicing strings

# Get the characters from position 2 to position 5 (not included):
b = "Hello, World!"
print(b[2:5])

# Get the characters from the start to position 5 (not included):
b = "Hello, World!"
print(b[:5])

# Get the characters from position 2, and all the way to the end:
b = "Hello, World!"
print(b[2:])


# upper case
upper='gayatri potadar'
print(upper.upper())

# Lower
lower='GAYATRI POTADAR'
print(lower.lower())

# white space
space='   GAYATRI BALKRISHNA POTADAR'
print(space.strip())

# replace

replace='Gayatri Potadar'
print(replace.replace('Gayatri', 'Aditya'))