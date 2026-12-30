## Easy level 
def is_palindrome(text):
    if text.lower() == text[::-1].lower():
        return True
    return False
print(is_palindrome("madam"))

## Medium level
def word_frequency(sentence):
    words = sentence.lower().split(" ")
    repeat = {}
    for word in words:
        if word in repeat:
            repeat[word] += 1
        else:
            repeat[word] = 1
    return repeat
print(word_frequency("Abdurohman ali ali ali wow Wow Ali"))

## Hard level 
def build_user_profile(name, *skills, **extra_info):
    unique_skills = list({name for name in skills if name.strip()})
    full_info = {
        "name": name,
        "skills": unique_skills,
        "skill_count": len(unique_skills),
        "details": extra_info
    }
    return full_info
print(build_user_profile("Tegist", "developer", "editor", "programmer", "editor", "  ", city="Semera", role="developer"))
print(build_user_profile("Abdurohman", "Developer", "Programmer", "Software engginer", city= "Addis Ababa", role="organizer"))