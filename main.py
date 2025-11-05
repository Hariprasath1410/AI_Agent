from gemini_client import chat_with_gemini
from voice import listen, speak

def text_mode():
    while True:
        user_input = input("You: ")
        if user_input == "exit":
            break
        reply = chat_with_gemini(user_input)
        print("AI:", reply)

def voice_mode():
    while True:
        try:
            user_input = listen()
            print("You:", user_input)
            reply = chat_with_gemini(user_input)
            print("AI:", reply)
            speak(reply)
        except:
            print("Could not understand, try again!")

if __name__ == "__main__":
    mode = input("Choose mode (text/voice): ")
    if mode == "voice":
        voice_mode()
    else:
        text_mode()
