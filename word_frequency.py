def word_frequency(text):
    punctuation=".,!?;:"

    text=text.lower()
    for char in punctuation:
        text=text.replace(char,"")

    words=text.split()

    frequency={}
    for word in words:
        if word in frequency:
            frequency[word]+=1
        else:
            frequency[word]=1
    return frequency


text = input("Enter the text: ")

print(word_frequency(text))








