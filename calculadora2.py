print("CALCULE SEU NUMERO:")
while True: 
    n1 = float(input())
    OPERADOR = input()
    n2 = float(input())

    mais = n1 + n2
    menos = n1 - n2
    multiplicar = n1 * n2
    dividir = n1 / n2
    if OPERADOR == "+" :
	    print(f"RESULTADO:{mais:.2f}")
    elif OPERADOR == "-" :
	    print(f"RESULTADO:{menos:.2f}")
    elif OPERADOR == "*" :
	    print(f"RESULTADO:{multiplicar:.2f}")
    elif OPERADOR == "/" :
	    print(f"RESULTADO:{dividir:.2f}")
	
    sair = input("continuar (c/s)")
    if sair == "s" :
        break
