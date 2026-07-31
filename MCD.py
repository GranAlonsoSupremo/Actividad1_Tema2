import math
def mcd(a,b):
    a = abs(a)
    b = abs(b)
    if a == 0 and b == 0:
        return 0
    while b != 0:
        a, b = b, a% b
    return a
num1 =int(input("Primer numero"))
num2 = int(input("Segundo numero"))
resultado = mcd(num1, num2)
resultado_math = math.gcd(num1,num2)
print("MCD Calculado", resultado)
print("MCD con el math", resultado_math)
print("los resultados si coinciden" if resultado == resultado_math else "no coinciden pai")
if num1 == 0 and num2 == 0:
    print("Caso especial ambos son cero")
else:
    print("programa terminado")