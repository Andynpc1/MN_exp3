import sympy as sp

def main():
    print("=== RESOLUCIÓN DE ECUACIONES NO LINEALES ===")
    print("1. Método de Bisección")
    print("2. Método de la Secante")
    print("3. Método de Newton-Raphson")
    print("4. Comparativo (Los tres métodos)")
    
    opcion = input("\nSeleccione el método a usar (1/2/3/4): ")
    
    if opcion not in ['1', '2', '3', '4']:
        print("Opción inválida. Ejecute el programa nuevamente.")
        return

    # Solicitar la función y la tolerancia/error (Ej: 1e-6)
    func_str = input("Ingrese la función f(x): ")
    tol = float(input("Ingrese el error o tolerancia (como 1e-6): "))

    # Preparar la función y su derivada automática usando SymPy
    x = sp.symbols('x')
    try:
        expr_f = sp.sympify(func_str)
        expr_df = sp.diff(expr_f, x)
        # Convertimos a funciones matemáticas nativas para mayor velocidad
        f_lamb = sp.lambdify(x, expr_f, 'math')
        df_lamb = sp.lambdify(x, expr_df, 'math')
    except Exception:
        print("\n¡ERROR! No se pudo interpretar la función. Asegúrese de escribirla bien.")
        return

    # --- DEFINICIÓN DE LOS 3 MÉTODOS INTERNOS ---
    
    def biseccion(a, b):
        if f_lamb(a) * f_lamb(b) >= 0:
            return "Fallo: No hay cambio de signo en el intervalo.", None, None
        iteraciones = 0
        while True:
            iteraciones += 1
            c = (a + b) / 2
            fc = f_lamb(c)
            if abs(fc) < tol:
                return iteraciones, c, abs(fc)
            if f_lamb(a) * fc < 0:
                b = c
            else:
                a = c
            if iteraciones > 100: break
        return iteraciones, c, abs(fc)

    def secante(x0, x1):
        iteraciones = 0
        while True:
            iteraciones += 1
            fx0 = f_lamb(x0)
            fx1 = f_lamb(x1)
            if fx1 - fx0 == 0: 
                return "Fallo: División por cero.", None, None
            x2 = x1 - fx1 * (x1 - x0) / (fx1 - fx0)
            fx2 = f_lamb(x2)
            if abs(fx2) < tol:
                return iteraciones, x2, abs(fx2)
            x0, x1 = x1, x2
            if iteraciones > 100: break
        return iteraciones, x2, abs(f_lamb(x2))

    def newton(x0):
        iteraciones = 0
        xi = x0
        while True:
            iteraciones += 1
            fxi = f_lamb(xi)
            dfxi = df_lamb(xi)
            if dfxi == 0: 
                return "Fallo: Derivada cero.", None, None
            x_sig = xi - (fxi / dfxi)
            fx_sig = f_lamb(x_sig)
            if abs(fx_sig) < tol:
                return iteraciones, x_sig, abs(fx_sig)
            xi = x_sig
            if iteraciones > 100: break
        return iteraciones, xi, abs(f_lamb(xi))

    # --- LÓGICA DE SOLICITUD DE SEMILLAS Y RESULTADOS ---
    
    if opcion == '1': # Bisección
        a = float(input("Ingrese el punto semilla 'a' (límite inferior): "))
        b = float(input("Ingrese el punto semilla 'b' (límite superior): "))
        it, raiz, err = biseccion(a, b)
        print("\n=== RESULTADO BISECCIÓN ===")
        if raiz is not None:
            print(f"Número de iteraciones : {it}")
            print(f"Raíz obtenida         : {raiz}")
            print(f"Error                 : {err}")
        else:
            print(it) # Imprime el texto de error

    elif opcion == '2': # Secante
        x0 = float(input("Ingrese el primer punto semilla (x_0): "))
        x1 = float(input("Ingrese el segundo punto semilla (x_1): "))
        it, raiz, err = secante(x0, x1)
        print("\n=== RESULTADO SECANTE ===")
        if raiz is not None:
            print(f"Número de iteraciones : {it}")
            print(f"Raíz obtenida         : {raiz}")
            print(f"Error                 : {err}")
        else:
            print(it)

    elif opcion == '3': # Newton-Raphson
        x0 = float(input("Ingrese el punto semilla (x_0): "))
        it, raiz, err = newton(x0)
        print("\n=== RESULTADO NEWTON-RAPHSON ===")
        if raiz is not None:
            print(f"Número de iteraciones : {it}")
            print(f"Raíz obtenida         : {raiz}")
            print(f"Error                 : {err}")
        else:
            print(it)

    elif opcion == '4': # Comparativo
        print("\n[Nota]: Ingrese dos semillas. Bisección y Secante usarán ambas. Newton usará el punto medio.")
        a = float(input("Ingrese el punto semilla 1 (x_0 / a): "))
        b = float(input("Ingrese el punto semilla 2 (x_1 / b): "))
        
        print("\n" + "="*70)
        print(f"{'MÉTODO':<18} | {'ITERACIONES':<12} | {'RAÍZ OBTENIDA':<15} | {'ERROR'}")
        print("-" * 70)
        
        # Bisección
        it_b, r_b, e_b = biseccion(a, b)
        if r_b is not None:
            print(f"{'Bisección':<18} | {it_b:<12} | {r_b:<15.6f} | {e_b:.2e}")
        else:
            print(f"{'Bisección':<18} | {it_b}")
            
        # Secante
        it_s, r_s, e_s = secante(a, b)
        if r_s is not None:
            print(f"{'Secante':<18} | {it_s:<12} | {r_s:<15.6f} | {e_s:.2e}")
        else:
            print(f"{'Secante':<18} | {it_s}")
            
        # Newton-Raphson (usando el punto medio de 'a' y 'b')
        punto_medio = (a + b) / 2
        it_n, r_n, e_n = newton(punto_medio)
        if r_n is not None:
            print(f"{'Newton-Raphson':<18} | {it_n:<12} | {r_n:<15.6f} | {e_n:.2e}")
        else:
            print(f"{'Newton-Raphson':<18} | {it_n}")
        print("="*70)

# El programa inicia aquí
if __name__ == '__main__':
    main()
