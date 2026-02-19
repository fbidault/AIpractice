from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"  # clé fictive
)

phrase = input("Entrer texte ici : ").strip()

response = client.chat.completions.create(
    model="mistral",
    messages=[
        {
            "role": "system",
            "content": """
            Tu es sociologue.
            Pour chaque phrase :
            - Identifie la norme sociale implicite
            - Identifie le mécanisme de socialisation
            - Identifie la dimension structurelle
            - Reformule en synthèse finale
            Ne dévie jamais de cette structure.
            """
        },
        {
            "role": "user",
            "content": f'Analyse la phrase suivante : "{phrase}"'
        }
    ],
    temperature=0.3
)

print(response.choices[0].message.content)
