meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "XD": "Una forma de reirse por chat",
            "AFK":"Lejos Del Teclado" ,
            "Trollear":"Provocar o molestar en redes sociales o chats"}



word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")
if word in meme_dict.keys():
    # ¿Qué debemos hacer si se encuentra la palabra?
    print (meme_dict[word])
else:
    # ¿Qué hacer si no se encuentra la palabra?
    print ("esta palabra no se encontro")
