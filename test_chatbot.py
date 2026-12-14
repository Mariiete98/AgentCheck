import chatbot

assert callable(chatbot.responder), "responder no es función"
assert isinstance(chatbot.MODELO_CHATBOT, str), "falta MODELO_CHATBOT"
assert isinstance(chatbot.CONOCIMIENTO, str) and len(chatbot.CONOCIMIENTO) > 100, "conocimiento vacío"
print("chatbot.py OK")
