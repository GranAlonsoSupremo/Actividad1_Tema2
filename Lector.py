def main():
    contador = 0
    while True:
        entrada = input("Palabra o numero ( pulsa espacio para terminar):  ")
        if entrada == " ":
            break
        try:
            if entrada.isdigit():
                entrada = str(entrada)
            print(entrada.upper())
            contador += 1
        except Exception as e:
            print("ERROR:", e)
    print("Programa terminado")
    print ("Cantidad de palabras procesadas: ", contador)
main()