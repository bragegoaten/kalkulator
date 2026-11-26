
print("Python Kalkulator")  #spurte gpt om den kunne gi meg alle commandsan til matte i python. ikke selve koden
print("bruk +, -, *, /, **, // og %")
print("Skriv 'exit' for å slutte")

while True:
    gamer = input("\nEnter calculation: ")
    if gamer == "exit":
        break
    try:
        answer = eval(equation)
        print("Answer:", answer)
    except:
        print("Invalid calculation!")

