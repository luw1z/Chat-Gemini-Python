from google import genai

client = genai.Client(api_key="Sua api aqui")

while True:
    pergunta = input("Você: ")

    if pergunta.lower() == "sair":
        break

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=pergunta
    )

    print("IA:", response.text)