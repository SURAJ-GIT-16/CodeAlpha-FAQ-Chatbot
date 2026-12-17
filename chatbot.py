
import nltk
import re

from nltk.corpus import stopwords
from nltk.tokenize import wordpunct_tokenize
from nltk.stem import PorterStemmer

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# --------------------------------------------------
# 1. DOWNLOAD AND INITIALIZE NLTK
# --------------------------------------------------

nltk.download("stopwords", quiet=True)

stop_words = set(stopwords.words("english"))
stemmer = PorterStemmer()


# --------------------------------------------------
# 2. FAQ DATABASE
# Each FAQ has multiple question variations.
# This improves question matching accuracy.
# --------------------------------------------------

faqs = [

    {
        "questions": [
            "What are the college admission requirements?",
            "What qualifications are required for admission?",
            "How can I get admission in college?",
            "What is the admission process?",
            "How do I apply for college admission?"
        ],
        "answer": "Students must complete their required qualifying examinations and submit the necessary documents."
    },

    {
        "questions": [
            "What documents are required for admission?",
            "Which documents do I need for admission?",
            "What certificates are needed for college admission?",
            "What paperwork is required to join college?"
        ],
        "answer": "You generally need academic marksheets, identity proof, photographs and other documents specified by the college."
    },

    {
        "questions": [
            "What are the college working hours?",
            "When does the college open?",
            "What time does college start and close?",
            "What are the college timings?"
        ],
        "answer": "College working hours generally depend on the department and academic timetable."
    },

    {
        "questions": [
            "How can I pay my college fees?",
            "What are the fee payment methods?",
            "How do I submit my semester fees?",
            "Can I pay my college fees online?",
            "Where can I pay my tuition fees?"
        ],
        "answer": "You can pay your college fees through the payment methods provided by the college administration."
    },

    {
        "questions": [
            "When will semester examinations take place?",
            "When are the semester exams?",
            "What is the examination schedule?",
            "When will my college exams start?",
            "Where can I check exam dates?"
        ],
        "answer": "Semester examination dates are announced through the official academic notices."
    },

    {
        "questions": [
            "How can I get my examination admit card?",
            "Where can I download my admit card?",
            "How do I get my exam hall ticket?",
            "When will the admit card be released?"
        ],
        "answer": "Students can obtain their admit cards through the college examination department or student portal."
    },

    {
        "questions": [
            "Does the college provide placement opportunities?",
            "Does the college offer jobs?",
            "Can students get jobs through the college?",
            "Does the college help students find employment?",
            "Are placement opportunities available?",
            "Does the college have campus recruitment?",
            "Is there a placement cell in the college?",
            "Will the college help me get a job?",
            "Can I get placed after graduation?",
            "Does the college provide campus placements?",
            "Does the college offer career opportunities?",
            "How can I get a job through college?"
        ],
        "answer": "The college placement cell provides placement assistance, career guidance and recruitment opportunities."
    },

    {
        "questions": [
            "How can I contact the college administration?",
            "What is the college contact number?",
            "How do I contact the college office?",
            "Where can I find college contact details?"
        ],
        "answer": "You can contact the college administration through the official college contact details."
    },

    {
        "questions": [
            "Is there a library in the college?",
            "Does the college have a library?",
            "Can students borrow books?",
            "Where is the college library?"
        ],
        "answer": "Yes, students can use the college library according to its rules and operating hours."
    },

    {
        "questions": [
            "Does the college have a computer laboratory?",
            "Is there a computer lab in college?",
            "Are computer labs available for students?",
            "Can students use computers in the lab?"
        ],
        "answer": "Yes, computer laboratories are available for practical sessions and academic activities."
    },

    {
        "questions": [
            "How can I apply for leave?",
            "How do I write a leave application?",
            "Whom should I contact for leave?",
            "What is the college leave procedure?"
        ],
        "answer": "You should submit a leave application to the concerned faculty member or department."
    },

    {
        "questions": [
            "Are scholarships available for students?",
            "How can I apply for a scholarship?",
            "Does the college provide scholarships?",
            "What financial assistance is available?",
            "Can students get government scholarships?"
        ],
        "answer": "Eligible students can apply for scholarships offered by government and other scholarship providers."
    },

    {
        "questions": [
            "How can I get my student ID card?",
            "Where can I collect my college ID card?",
            "How do I apply for a student identity card?",
            "When will I receive my college ID?"
        ],
        "answer": "Contact the college administration or student section to obtain your student ID card."
    },

    {
        "questions": [
            "Does the college provide internship assistance?",
            "Can students get internships through college?",
            "Does the college help students find internships?",
            "Are internship opportunities available?",
            "How can I apply for an internship?"
        ],
        "answer": "Students can seek internship guidance and opportunities through the placement cell and faculty."
    },

    {
        "questions": [
            "Where can I find the academic calendar?",
            "How can I check the college academic calendar?",
            "Where are college notices published?",
            "When will the academic calendar be released?"
        ],
        "answer": "The academic calendar is generally available through official college notices or the student portal."
    }

]


# --------------------------------------------------
# 3. TEXT PREPROCESSING
# --------------------------------------------------

def preprocess(text):

    # Convert text to lowercase
    text = text.lower()

    # Remove numbers and special characters
    text = re.sub(r"[^a-z\s]", " ", text)

    # Tokenize text into individual words
    tokens = wordpunct_tokenize(text)

    cleaned_tokens = []

    for word in tokens:

        # Remove stopwords and apply stemming
        if word.isalpha() and word not in stop_words:

            stemmed_word = stemmer.stem(word)

            cleaned_tokens.append(stemmed_word)

    return cleaned_tokens


# --------------------------------------------------
# 4. PREPARE FAQ QUESTIONS FOR TF-IDF
# --------------------------------------------------

all_questions = []

# Keep track of which FAQ each question belongs to
question_faq_mapping = []

for faq_index, faq in enumerate(faqs):

    for question in faq["questions"]:

        all_questions.append(question)

        question_faq_mapping.append(faq_index)


# Convert questions into TF-IDF vectors
vectorizer = TfidfVectorizer(
    tokenizer=preprocess,
    token_pattern=None,
    lowercase=False,
    ngram_range=(1, 2),
    sublinear_tf=True
)

faq_vectors = vectorizer.fit_transform(all_questions)


# --------------------------------------------------
# 5. FIND THE BEST MATCHING FAQ
# --------------------------------------------------

def get_response(user_question):

    # Convert user question into a TF-IDF vector
    user_vector = vectorizer.transform([user_question])

    # Check whether the question contains recognizable words
    if user_vector.nnz == 0:

        return "Sorry, I couldn't understand your question. Please try asking differently."

    # Calculate cosine similarity
    similarity_scores = cosine_similarity(
        user_vector,
        faq_vectors
    )[0]

    # Find the best score for each FAQ
    faq_scores = [0.0] * len(faqs)

    for question_index, score in enumerate(similarity_scores):

        faq_index = question_faq_mapping[question_index]

        # Keep the highest matching score for each FAQ
        faq_scores[faq_index] = max(
            faq_scores[faq_index],
            float(score)
        )

    # Find the FAQ with the highest score
    best_match_index = faq_scores.index(max(faq_scores))

    best_score = faq_scores[best_match_index]

    # Minimum similarity threshold
    MIN_SIMILARITY = 0.20

    if best_score < MIN_SIMILARITY:

        return "Sorry, I couldn't find a suitable answer. Please contact the college administration."

    # Return the matching answer
    return faqs[best_match_index]["answer"]


# --------------------------------------------------
# 6. MAIN CHATBOT
# --------------------------------------------------

def chatbot():

    print("\n" + "=" * 55)
    print("             COLLEGE FAQ CHATBOT")
    print("=" * 55)

    print("\nHello! Welcome to the College FAQ Chatbot.")
    print("Ask me anything about college.")
    print("Type 'exit' to end the conversation.")

    while True:

        user_question = input("\nYou: ").strip()

        # Exit chatbot
        if user_question.lower() in ["exit", "quit", "bye"]:

            print("\nChatbot: Thank you for using the FAQ Chatbot. Goodbye!")

            break

        # Check empty input
        if not user_question:

            print("Chatbot: Please enter a question.")

            continue

        # Get chatbot response
        response = get_response(user_question)

        print("Chatbot:", response)


# --------------------------------------------------
# 7. RUN THE CHATBOT
# --------------------------------------------------

if __name__ == "__main__":

    chatbot()
