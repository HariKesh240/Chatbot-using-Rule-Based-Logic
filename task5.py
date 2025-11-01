import time
from datetime import datetime, date

def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you today?"
    elif "how are you" in user_input:
        return "I'm just code, but thanks for asking! How about you?"
    elif "your name" in user_input:
        return "I'm a simple Python chatbot — your digital buddy in text form."
    elif "bye" in user_input or "exit" in user_input:
        return "Goodbye! Have a great day!"
    elif "time" in user_input:
        return f"The current time is {datetime.now().strftime('%H:%M:%S')}"
    elif "date" in user_input:
        return f"Today's date is {date.today()}"
    else:
        return "I'm not sure I understand that. Try asking something else."

print("Chatbot: Hi! I'm your friendly rule-based chatbot. Type 'bye' to exit.")

while True:
    user_input = input("You: ")
    if "bye" in user_input.lower():
        time.sleep(1)
        print("Chatbot: Goodbye! Take care.")
        break
    time.sleep(1)  
    print("Chatbot:", chatbot_response(user_input))
