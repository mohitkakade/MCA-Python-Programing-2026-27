text = input("Enter a sentence: ")

clean_text = text.strip()

print("Length:", len(clean_text))
print("Uppercase:", clean_text.upper())
print("Lowercase:", clean_text.lower())

old_word = input("Enter word to replace: ")
new_word = input("Enter new word: ")

print("After Replacement:", clean_text.replace(old_word, new_word))

character = input("Enter character to count: ")
print("Character Count:", clean_text.count(character))

start = input("Enter starting substring: ")
end = input("Enter ending substring: ")

print("Starts With:", clean_text.startswith(start))
print("Ends With:", clean_text.endswith(end))

print("Concatenation:", clean_text + " Welcome")
print("Repetition:", clean_text * 2)
print("'Python' Present:", "Python" in clean_text)

# OUTPUT:
# Enter a sentence: Hello Python World
# Length: 18
# Uppercase: HELLO PYTHON WORLD
# Lowercase: hello python world
# Enter word to replace: Python
# Enter new word: Java
# After Replacement: Hello Java World
# Enter character to count: o
# Character Count: 3
# Enter starting substring: Hello
# Enter ending substring: World
# Starts With: True
# Ends With: True
# Concatenation: Hello Python World Welcome
# Repetition: Hello Python WorldHello Python World
# 'Python' Present: True
