import nltk
from nltk.chat.util import Chat, reflections

pairs = [
        [r"hello",["hi how are you","hi how can i help you"]],
        [r"i am (.*)",["why are you %1?","what makes you %1"]],
        [r"my mother is(.*)",["why is she %1"]],
        [r"i feel (.*)",["how long have you been %1"]],
        [r"my name is(.*)",["hello %1","how can i help you %1"]]
 ]

chatbot = Chat(pairs,reflections)

def get_eliza_response(user_input: str) -> str:
    return eliza_chatbot.respond(user_input)

if __name__ == "__main__":
    print("ELIZA Chatbot")
    print("Type 'quit' to stop.\n")
    chatbot.converse()