def seidel (A,B, x0=None, tolerancia=1e-6, max_iter=100):
    n = len(A)

    if x0 is None:
        x= [0.0 for _ in range(n)]
    else:
        x= x0.copy()
    
    for iteracao in range(max_iter):
        x_antigo = x.copy()

        for i in range(n):
            soma = 0

            for j in range(n):
                if j!=i:
                    soma+= A[i][j]*x[j]
            
            x[i] = (b[i]-soma) /A[i][i]

        erro = max(abs(x[i] - x_antigo[i] )for i in range(n))

        print(f"Iteracao{iteracao +1}: {x} | Erro: {erro}")

        if erro < tolerancia:
            print("\n Convergiu")
            return x
        
    print("\n Nao convergiu")
    return x



A = [
    [2, -1],
    [1, 2]
]

b =[1,3]

resultado = seidel(A, b)

print("\n Solucao aproximada: ")
for i, valor in enumerate(resultado):
    print(f"x{i+1} = {valor}")
