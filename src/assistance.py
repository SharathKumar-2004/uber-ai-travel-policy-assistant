
import re

from src.router import route_question
from src.memory import ConversationMemory
from src.context_resolver import classify_context


# Conversation memory
memory = ConversationMemory()

# Store the most recent conversation exchange
last_user_question = None
last_assistant_answer = None


def is_casual_message(question):
    """Identify greetings and simple casual messages."""

    q = question.lower().strip()
    q = re.sub(r"[!.?,]+$", "", q)

    casual_messages = {
        "hi": "Hi! How can I help you with your business travel today?",
        "hello": "Hello! How can I assist you today?",
        "hey": "Hey! What can I help you with?",
        "good morning": "Good morning! How can I assist you today?",
        "good afternoon": "Good afternoon! How can I help you?",
        "good evening": "Good evening! How can I assist you?",
        "thanks": "You're welcome! Let me know if you need anything else.",
        "thank you": "You're most welcome! Happy to help.",
        "bye": "Goodbye! Have a great day.",
        "goodbye": "Goodbye! Have a great day.",
        "see you": "See you! Have a great day."
    }

    return casual_messages.get(q)


def is_follow_up(question):
    """Identify questions that depend on previous conversation."""

    q = question.lower()

    follow_up_patterns = [
        r"\bit\b",
        r"\bthat\b",
        r"\bthis\b",
        r"\bthose\b",
        r"\bthem\b",
        r"\bwhat if\b",
        r"\bwhat happens if\b",
        r"\bwhat about\b",
        r"\bhow about\b",
        r"\bexceed\b",
        r"\bexceeded\b",
        r"\babove that\b",
        r"\bover that\b",
        r"\bmore than that\b",
        r"\band then\b"
    ]

    return any(
        re.search(pattern, q)
        for pattern in follow_up_patterns
    )


def build_contextual_question(question):
    """Combine a follow-up question with the previous exchange."""

    global last_user_question, last_assistant_answer

    if not last_user_question or not last_assistant_answer:
        return question

    return f"""
Previous conversation:

User: {last_user_question}

Assistant: {last_assistant_answer}

Current user follow-up question:
{question}

Instructions:
Understand the current question using the previous conversation.

Resolve references such as:
- it
- that limit
- this amount
- exceed it
- above that
- what happens if

Continue the previous topic when appropriate.
Answer the current question directly.
Do not repeat the previous answer unnecessarily.
Use the company policy context to provide an accurate answer.

Current question: {question}
"""


def travel_assistant(question):

    global last_user_question, last_assistant_answer

    if not question or not question.strip():
        return "Please enter a question."

    question = question.strip()

    try:
        # 1. Handle casual conversation
        casual_response = is_casual_message(question)

        if casual_response:
            memory.add_message("user", question)
            memory.add_message("assistant", casual_response)
            return casual_response

        # 2. Identify whether this is a follow-up
        if is_follow_up(question):
            contextual_question = build_contextual_question(question)
        else:
            contextual_question = question

        # 3. Classify the contextualized question
        category = classify_context(contextual_question)

        print("\nQuestion Category:", category)

        # 4. Handle unrelated questions
        if category == "out_of_scope":
            result = (
                "I'm your company Travel and Policy Assistant. "
                "I can help with travel policies, employee eligibility, "
                "trip validation, approvals, and reimbursements."
            )

        # 5. Handle unclear questions
        elif category == "unclear":
            result = (
                "Could you clarify your question? "
                "I can help with company travel policies, "
                "employee eligibility, trip validation, "
                "and reimbursement."
            )

        # 6. Route the question
        else:
            result = route_question(contextual_question)

        # 7. Save conversation
        memory.add_message("user", question)
        memory.add_message("assistant", str(result))

        # Update context for the next follow-up
        last_user_question = question
        last_assistant_answer = str(result)

        return result

    except Exception:
        print("Assistant error:")
        import traceback
        traceback.print_exc()

        return "Sorry, I couldn't process your request. Please try again."


def reset_conversation():

    global last_user_question, last_assistant_answer

    memory.reset()

    last_user_question = None
    last_assistant_answer = None


if __name__ == "__main__":

    print("AI Travel & Policy Assistant")
    print("Type 'exit' to stop.")
    print("Type 'reset' to clear conversation memory.\n")

    while True:

        question = input("You: ")

        if question.lower().strip() == "exit":
            print("Assistant: Goodbye!")
            break

        if question.lower().strip() == "reset":
            reset_conversation()
            print("Assistant: Conversation memory cleared.")
            continue

        answer = travel_assistant(question)

        print("\nAssistant:", answer)
        print("-" * 60)
