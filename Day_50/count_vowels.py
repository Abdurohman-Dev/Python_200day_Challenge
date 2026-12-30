def count_vowels(text):
    if not text:
        return 0
    count = 0
    for n in text.lower():
        if n in ("a,e,i,o,u"):
            count += 1
    return count
print(count_vowels("Abdurohman ali mohammed ali merfu mohammed "))