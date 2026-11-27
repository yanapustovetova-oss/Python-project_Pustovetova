#Дана строка, состоящая из русских слов, набранных заглавными буквами и разделенных пробелами (одним или несколькими).
# Преобразовать каждое слово в строке, заменив нем все последующие вхождения его первой буквы на символ ".".

s = input("Введите строку: ")
words = s.split(' ')
result_words = []

first_letter = words[0][0]

for i in range(len(words)):
    word = words[i]

    if word != "":
        if i == 0:
            result_words.append(word)
        else:
            new_word = ""
            for ch in word:
                if ch == first_letter:
                    new_word += '.'
                else:
                    new_word += ch
            result_words.append(new_word)
    else:
        result_words.append("")

print(" ".join(result_words))