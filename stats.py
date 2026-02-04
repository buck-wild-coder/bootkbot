def get_num_words(book):
    data = book.split()
    return len(data)

def count_letter(book):
    words = book.lower()
    letter_count = {}
    for char in words:
        if char not in letter_count:
            letter_count[char] = 1
        else:
            letter_count[char] = letter_count[char] +1
    return letter_count
    
def sort_on(item):
    return item["num"]

def sort_dict(dictionary):
    sorted_dict = []
    new_dict = {}
    
    for keys in dictionary:
        #print(keys)
        new_dict = {
            "char": keys,
            "num": dictionary[keys],
        }
        sorted_dict.append(new_dict)
        sorted_dict.sort(key=sort_on, reverse=True)

    return sorted_dict