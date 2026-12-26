from chatbot import get_answer

while True:
    question = input("\nYou: ")

    if question.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    answer = get_answer(question)
    print("Chatbot:", answer)