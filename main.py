meme_dict = {
    "cringe": "dar pena ajena o una situacion muy embarasosa",
    "lol": "una respuesta a algo comunmente gracioso",
    "shadowban": "que te eliminen de un grupo o fandom sin avisar o advertencias",
    "creepy": "aterrador",
    "syubau": "forma insultante para que te calles"
}
for i in range(5):
    word = input("Escribe una palabra que no entiendas (¡con minusculas!): ")
    
    if word in meme_dict.keys():
        print(word, "significa:",meme_dict[word])
    else:
        print("o no lo escribiste bien o no la tengo, intenta otra vez")
    print("te quedan ", 5 - i," intentos")
        
        
