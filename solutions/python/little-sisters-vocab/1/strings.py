def add_prefix_un(word):
    prefix = "un"
    new_word = prefix + word
    return new_word
result = add_prefix_un("dependable")
print(result)

def make_word_groups(vocab_words):
    prefix = vocab_words[0]
    words = vocab_words[1:]
    
    return prefix + " :: " + prefix + (" :: " + prefix).join(words)

result = (make_word_groups(['pre', 'serve', 'dispose', 'position']))
print(result)

def remove_suffix_ness(word):
    less_ness = word.removesuffix("ness")

    if less_ness.endswith("i"):
        return less_ness[:-1] + "y"

    return less_ness
result = remove_suffix_ness("Sadness")

    
def adjective_to_verb(sentence, index):
    words = sentence.split()
    word = words[index].rstrip(".")
    suffix_word = word + "en"
    return suffix_word

result = adjective_to_verb("I neet to make that bright", -1)
print(result)