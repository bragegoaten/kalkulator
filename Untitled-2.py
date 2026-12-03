
print("Python Kalkulator")  #spurte gpt om den kunne gi meg alle commandsan til matte i python. ikke selve koden
print("Bruk +, -, *, /, **, // eller %")
print("Skriv 'exit' for å slutte")

while True:
    gamer = input("\nSkriv hele regenstykket: ")
    if gamer == "exit":
        print("Ha en fin dag!")
        break
    try:
        answer = eval(gamer)
        print(gamer, "=", answer)
        vil = input("\nVil du regne videre? ")
    except:
        print("Fungerer ikke din omskjærte, nedlagte, gravsteinet, skrukkete, skummete, halvskrudde faen!")
    if vil == "ja" or "Ja":
        gargammel = input("skriv det du vil plusse på svaret: ")
        if gargammel == "exit":
            print("Ha en fin dag!")
            break
        try:
            gamer2 = eval(gargammel)
            answer2 = eval(str(gamer2 + answer))
            print(answer2)
        except:
            print("funker ikke. start på nytt.")
    if vil == "nei":
            break
    if vil == "barbie girl":
        f = (open('Heyken!.txt', 'r'))
        file_contents = f.read()
        print(file_contents)