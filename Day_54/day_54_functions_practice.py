# ## very easy 
# def safe_divide(a,b):
#     if b == 0:
#         return None
#     return round(a / b, 2)
# print(safe_divide(80,3))
# ## medium level
# def find_common_items(list1, list2):
#     common = []
#     for item in list1:
#         if item in list2 and item not in common:
#             common.append(item)
#     return common
# print(find_common_items(["Abdu", 3, "Ali", 4], ["Ali", 4, "tgist", "Abrham"]))
# print(find_common_items([3, 4, 6], [5,9,0]))

## hard level
def analyze_text(text):
    char_count = len(text.replace(" ",""))
    words = text.split()
    word_count = len(words)
    longest_word = max(words, key=len) if words else None
    vowel_count = 0
    for ch in text.lower():
        if ch in ("aeiou"):
            vowel_count += 1
    return {
        "char_count": char_count,
        "word_count": word_count,
        "longest_word": longest_word,
        "vowel_count": vowel_count
    }
print(analyze_text(""))
print(analyze_text("Abdurohman Ali Mohamed"))