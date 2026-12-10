
print("Python Kalkulator")  # spurte gpt om den kunne gi meg alle commandsan til matte i python. ikke selve koden
print("Bruk +, -, *, /, **, // eller %")
print("Skriv 'exit' for å slutte")

while True:
    gamer = input("\nSkriv hele regenstykket: ")  # \n er en line breaker og setter linjen et hakk ned
    if gamer == "exit":     # om du skriver exit på noen av inputene så slutter koden.
        print("Ha en fin dag!")
        break
    try:
        answer = eval(gamer)    # eval evaluerer mattestykket og regner det ut. som gjør at du slipper en lang kode som det er på kalkulator filen
        print(gamer, "=", answer)
        vil = input("\nVil du regne videre? ")
    except:
        print("Funker ikke. Start på nytt")
        break
    if vil.lower() == "ja":
        gargammel = input("skriv det du vil plusse på svaret: ")
        if gargammel == "exit":
            print("Ha en fin dag!")
            break
        try:    # try/expect command gjør at du hvis if ikke funker i try så går koden til excepet
            gamer2 = eval(gargammel)
            answer2 = (str(gamer2 + answer))
            print("\n", gargammel, "\nSvar =", answer2)
            print("\nHistorikk:", "\n", gamer, "=", answer, "\n", gamer2, "+", answer, "=", answer2)
        except:
            print("funker ikke. start på nytt.")

    elif vil.lower() == "barbie girl":          # fikk hjelp av gpt for denne delen. lower gjør alle bokstavene til små bokstaver
         with open("Heyken!.txt", "r", encoding="utf-8") as f:
             file_contents = f.read()
         print(file_contents)
    elif vil.lower() == "nei":
        print("Ha en fin dag!")
        break  # stopper koden