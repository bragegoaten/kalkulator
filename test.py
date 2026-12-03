print("Python Kalkulator")  #spurte gpt om den kunne gi meg alle commandsan til matte i python. ikke selve koden
print("bruk +, -, *, /, **, // og %")
print("Skriv 'exit' for å slutte")

while True:
    gamer = input("\nSkriv hele regnestykket: ")
    if gamer == "exit":
        print("Ha en fin dag!")
        break
    try:
        if vil == "ja":
            print(gamer, "+", answer, "=", answer2)
        else:
            answer = eval(gamer)
            print(gamer, "=", answer)
            vil = input("\nvil du regne videre? ")
    except:
        print("Fungerer ikke din omskjærte, nedlagte, gravsteinet, skrukkete, skummete, halvskrudde faen!")
    if vil == "ja":
        answer2 = answer
    else:
        break
    