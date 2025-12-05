import string

print("Ćao! Ja sam tvoj košarkaški pomoćnik. Pitaj me nešto!")
print("Ako želiš da završiš, napiši 'kraj'.")

odgovori = {
    "ko je trenutni najbolji igrac": "Nikola Jokic.",
    "ko je najbolji suter": "Stephen Curry."
}

while True:
    pitanje = input("Ti: ").lower().strip()
    pitanje = pitanje.translate(str.maketrans('', '', string.punctuation))

    if pitanje == "kraj":
        print("Ćao! Hvala na razgovoru.")
        break
    elif pitanje in odgovori:
        print("Bot:", odgovori[pitanje])
    else:
        print("Bot: Nažalost, ne znam odgovor na to pitanje.")

