def formula(expressao, x):
    resultado = eval(expressao, {"x" : x})
    return resultado

def verifica_tvi(expressao,a,b):
    funcaoa = formula(expressao,a)
    funcaob = formula(expressao,b)

    return funcaoa * funcaob <  0

def bissecao(expressao,a,b, tolerancia):
    if verifica_tvi(expressao, a, b):
        while (b - a ) > tolerancia:
            meio = (a+b)/2
            if verifica_tvi(expressao, a, meio):
                b = meio
            else:
                a = meio

        return meio

    else:
        print("O metodo do TVI não se aplica.")





    
    


