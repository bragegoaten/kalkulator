
print("Python Kalkulator")  #spurte gpt om den kunne gi meg alle commandsan til matte i python. ikke selve koden
print("bruk +, -, *, /, **, // og %")
print("Skriv 'exit' for å slutte")

while True:
    gamer = input("Enter calculation: ")
    if gamer == "exit":
        break
    try:
        answer = eval(gamer)
        print(gamer, "=", answer)
    except:
        print("Fungerer ikke din omskjærte, nedlagte, gravsteinet, skrukkete, skummete, halvskrudde faen")

