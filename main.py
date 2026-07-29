from brain.ollama_provider import OllamaProvider
from memory.conversation import ConversationMemory


mei = OllamaProvider()
memory = ConversationMemory()

print("=== Mei v0.2 ===")
print("Digite 'sair' para encerrar.\n")


while True:
    mensagem = input("Você: ")

    if mensagem.lower() == "sair":
        break

    memory.add_user_message(mensagem)

    resposta = mei.chat(memory.get_messages())

    memory.add_assistant_message(resposta)

    print(f"\nMei: {resposta}\n")