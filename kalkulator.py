
tall1 = int(input("hvilket hele tall vil du bruke for det første tall?"))
tall2 = int(input("hvilket hele tall vil du bruke for det andre tallet?"))
hva = input("hva vil du gjøre med tallene?")
hva_du_Vil = input("vil du ha flere tall?")
if hva_du_Vil == "ja":
    print (hvor = input("hvor mange flere?"))
elif hva == "gange" or hva == "multiplisere" or hva == "*":
    print(tall1, "*", tall2, "=", tall1 * tall2)
elif hva == "addere" or hva == "pluss" or hva == "+":
    print(tall1, "+", tall2, "=", tall1 + tall2)
elif hva == "subtrahere" or hva == "minus" or hva == "-":
    print(tall1, "-", tall2, "=", tall1 - tall2)
elif hva == "dele" or hva == "dividere" or hva == "/":
    print(tall1, "/", tall2, "=", tall1 / tall2)
elif hva == "opphøy" or hva == "**" or hva == "^":
    print(tall1, "**", tall2, "=", tall1 ** tall2)
else:
    print("nope, det funker ikke din nedsatte, grumlete, idiotiske, uharmoniske, kløende, omskjærte dritt unge!")
if hvor == >0 