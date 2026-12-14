def capitalize_title(title):
    result = title.title()
    return result

print(capitalize_title('my hobbies'))

def check_sentence_ending(sentence):
    return sentence.endswith('.')
result = check_sentence_ending("I like to hike, bake, and read.")
print(result)

def clean_up_spacing(sentence):
    return sentence.strip()
result = clean_up_spacing(" I like to go on hikes with my dog.  ")
print(result)

def replace_word_choice(sentence, old_word, new_word):
    return sentence.replace(old_word, new_word)
result = replace_word_choice("I bake good cakes", "good", "amazing")
print(result)