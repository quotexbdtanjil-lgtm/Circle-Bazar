with open('app/src/main/java/com/example/MainActivity.kt', 'r') as f:
    text = f.read()

# Let's see the first 500 characters
print(repr(text[:500]))
