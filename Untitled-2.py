
print("Python Kalkulator")  #spurte gpt om den kunne gi meg alle commandsan til matte i python. ikke selve koden
print("bruk +, -, *, /, **, // og %")
print("Skriv 'exit' for å slutte")

while True:
    gamer = input("\nEnter calculation: ")
    if gamer == "exit":
        print("Ha en fin dag!")
        break
    try:
        answer = eval(gamer)
        print(gamer, "=", answer)
        vil = input("\nvil du regne videre? ")
    except:
        print("Fungerer ikke din omskjærte, nedlagte, gravsteinet, skrukkete, skummete, halvskrudde faen!")
    if vil == "ja":
        gargammel = input("skriv det du vil regne: ")
        if gargammel == "exit":
            print("Ha en fin dag!")
            break
        try:
            gamer2 = eval(gargammel)
            answer2 = eval(str(gamer2 + answer))
            print(answer2)
        except:
            print("funker ikke. start på nytt.")