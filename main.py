meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "67": "Algo sin importancia"
            "RANDOM": "Algo aleatorio"
            }

word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

if word in meme_dict.keys():
    # ¿Qué debemos hacer si se encuentra la palabra?
    print("Singnifica", meme_dict[word])
else:
    # ¿Qué hacer si no se encuentra la palabra?
    print("esa palabra no esta disponible")
