print("Welcome! I'm your intelligent chatbot.Let's get started.")

while True:
    user=input("you:" ).lower()

    if user=="hello":
        print("Bot: hi!")
    elif user=="hi":
        print("Bot:hello")
    elif user=="what is your name?":
        print("Bot: I'm SmartBot AI,")
    elif user=="what are you doing":
        print("Bot:I processing your message and assisting you with inforations!")
    elif user=="what is your goal":
        print("Bot:My goal is to assist you.answer your questions,and mark your tasks easier.")
    elif user=="help me":
        print("Bot: sure! what do you need help with?")
    elif user=="what can you do?":
        print("Bot: I can answer your questions and speak to you")
    elif user=="what is life":
        print("Bot:life is journey of learning,growing,and creating meaningful memories.Every challenge is an opportunity to become stronger.")
    elif user=="good evening":
        print("Bot: Good Evening!")
    elif user=="good morning":
        print("Bot:Good Morning!")
    elif user=="good night":
        print("Bot:Good Night!")
    elif user=="thank you":
        print("Bot:Thank you for your kind words! I' hereto assist you anytime.")
    elif user=="how are you":
        print("Bot: I'm doing well,thank you for asking ! how can i am help you today?")
    elif user=="bye":
        print("Bot: Goodbye! It was nice talking to you.Have a great day!")
        break
    else:
        print("Bot:I'm sorry, I didn't understand that.")