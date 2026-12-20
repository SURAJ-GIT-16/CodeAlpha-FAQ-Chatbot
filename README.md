# 🎓 College FAQ Chatbot

**CodeAlpha Python Internship – Task 2**

## 📌 Project Description

The College FAQ Chatbot is a Python-based chatbot application that helps students get answers to frequently asked questions about college.

The chatbot uses Natural Language Processing (NLP) techniques to preprocess user questions and find the most relevant answers from a predefined FAQ database.

It uses TF-IDF (Term Frequency-Inverse Document Frequency) and Cosine Similarity to match user questions with stored questions.

The project also includes a simple interactive web interface developed using Streamlit.

## 🚀 Technologies Used

- **Python 3.14.7** – Main programming language.
- **NLTK** – Natural Language Processing and text preprocessing.
- **Scikit-learn** – TF-IDF vectorization and cosine similarity.
- **Streamlit** – Interactive web-based chatbot interface.

## ✨ Features

- Interactive chatbot for college-related FAQs.
- Text preprocessing using NLTK.
- Tokenization and stopword removal.
- Stemming using Porter Stemmer.
- TF-IDF-based text vectorization.
- Cosine similarity for question matching.
- Multiple question variations for better matching.
- Automatic response generation.
- Handles unknown or unrelated questions.
- Web-based chat interface using Streamlit.
- Chat history and Clear Chat functionality.

## 📂 Project Structure

```text
CodeAlpha-FAQ-Chatbot/
│
├── chatbot.py
│   Main chatbot logic and FAQ database
│
├── app.py
│   Streamlit web application
│
├── README.md
│   Project documentation
│
└── CodeAlpha_Task2_FAQ_Chatbot_Interface.png
    Screenshot of the chatbot interface
```

## ⚙️ Installation and Setup

### 1. Install Python

Download and install Python from:

https://www.python.org/downloads/

### 2. Install Required Libraries

Open the terminal in VS Code and execute:

```bash
pip install nltk scikit-learn streamlit
```

### 3. Run the Terminal-Based Chatbot

Execute:

```bash
python chatbot.py
```

### 4. Run the Streamlit Web Application

Execute:

```bash
streamlit run app.py
```

The application will open in your browser.

Local application URL:

```text
http://localhost:8501
```

## 🧠 How It Works

1. The user enters a question.
2. The chatbot converts the text to lowercase and removes unnecessary characters.
3. NLTK performs tokenization, stopword removal and stemming.
4. TF-IDF converts the FAQ questions into numerical vectors.
5. Cosine Similarity compares the user's question with the stored FAQ questions.
6. The chatbot identifies the best matching FAQ.
7. The corresponding answer is displayed to the user.
8. If no suitable match is found, the chatbot displays a fallback message.

## 🧪 Example Questions

The chatbot can answer questions such as:

- What are the college admission requirements?
- How can I pay my college fees?
- Does the college offer jobs?
- How can I get my examination admit card?
- Are scholarships available?
- Can students get internships?
- Is there a library in the college?

For unrelated questions, the chatbot displays an appropriate fallback response.

## 📸 Screenshot

The project includes a graphical interface built with Streamlit.

![College FAQ Chatbot Interface](CodeAlpha_Task2_FAQ_Chatbot_Interface.png)

## 🔮 Future Improvements

- Add more college-related FAQs.
- Improve semantic question understanding.
- Add voice-based question input.
- Integrate a database to store FAQs.
- Improve the user interface and chatbot design.

## 👨‍💻 Internship Information

**Organization:** CodeAlpha  
**Internship:** Python Programming Internship  
**Task:** Task 2 – FAQ Chatbot

---

*Developed as part of the CodeAlpha Python Internship.*
