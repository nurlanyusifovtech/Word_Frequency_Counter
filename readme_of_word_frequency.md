# Word Frequency Counter

A simple Python program that counts how many times each word appears in a given text.

## 📌 Features

- Converts all words to lowercase (case-insensitive).
- Removes common punctuation (`. , ! ? ; :`).
- Counts the frequency of each word.
- Returns the result as a Python dictionary.

## 🛠️ Technologies Used

- Python 3

## 📂 How It Works

1. The user enters a sentence or paragraph.
2. The program converts the text to lowercase.
3. It removes punctuation marks.
4. It splits the text into individual words.
5. It counts the occurrences of each word.
6. The frequency dictionary is printed.

## 💻 Code

```python
def word_frequency(text):
    punctuation = ".,!?;:"

    text = text.lower()

    for char in punctuation:
        text = text.replace(char, "")

    words = text.split()

    frequency = {}

    for word in words:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

    return frequency


text = input("Enter the text: ")

print(word_frequency(text))
```

## ▶️ Example

**Input**

```
Enter the text: Python is great! Python is easy, and python is powerful.
```

**Output**

```python
{
    'python': 3,
    'is': 3,
    'great': 1,
    'easy': 1,
    'and': 1,
    'powerful': 1
}
```

## ⏱️ Time Complexity

- **Time:** `O(n)`
- **Space:** `O(n)`

where **n** is the number of words in the input text.

## 📖 Concepts Practiced

- Functions
- Dictionaries
- Loops
- String methods
- Conditional statements
- Text preprocessing
- Algorithmic thinking

## 🎯 Learning Goal

This project demonstrates a common text preprocessing task that is frequently used in Natural Language Processing (NLP) and Machine Learning before analyzing textual data.