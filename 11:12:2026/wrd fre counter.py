count = {}
text = input("Enter a sentence: ")
for word in text.split():
    count[word] = count.get(word, 0) + 1
for w in count:
    print(w, ":", count[w])