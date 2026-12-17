
import streamlit as st

from chatbot import get_response


# ----------------------------------------
# 1. PAGE CONFIGURATION
# ----------------------------------------

st.set_page_config(
    page_title="College FAQ Chatbot",
    page_icon="🎓",
    layout="centered"
)


# ----------------------------------------
# 2. CUSTOM PAGE DESIGN
# ----------------------------------------

st.title("🎓 College FAQ Chatbot")

st.caption(
    "Your virtual assistant for college-related questions."
)

st.markdown("---")


# ----------------------------------------
# 3. SIDEBAR
# ----------------------------------------

with st.sidebar:

    st.title("🎓 College Assistant")

    st.write(
        "Ask questions about admissions, fees, "
        "examinations, placements and more."
    )

    st.markdown("---")

    st.subheader("Example Questions")

    st.write("• What are the admission requirements?")
    st.write("• How can I pay my college fees?")
    st.write("• Does the college offer jobs?")
    st.write("• How can I apply for an internship?")
    st.write("• Where can I get my ID card?")

    st.markdown("---")

    st.caption("Developed as CodeAlpha Internship Task 2.")

    if st.button("🗑️ Clear Chat"):

        st.session_state.messages = [
            {
                "role": "assistant",
                "content": (
                    "Hello! Welcome to the College FAQ Chatbot. "
                    "How can I help you today?"
                )
            }
        ]

        st.rerun()


# ----------------------------------------
# 4. INITIALIZE CHAT HISTORY
# ----------------------------------------

if "messages" not in st.session_state:

    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hello! Welcome to the College FAQ Chatbot. "
                "How can I help you today?"
            )
        }
    ]


# ----------------------------------------
# 5. DISPLAY PREVIOUS MESSAGES
# ----------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# ----------------------------------------
# 6. USER INPUT AND CHATBOT RESPONSE
# ----------------------------------------

user_question = st.chat_input(
    "Ask me anything about college..."
)

if user_question:

    # Display user's message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_question
        }
    )

    with st.chat_message("user"):

        st.markdown(user_question)

    # Generate chatbot response
    response = get_response(user_question)

    # Save chatbot response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )

    # Display chatbot response
    with st.chat_message("assistant"):

        st.markdown(response)
