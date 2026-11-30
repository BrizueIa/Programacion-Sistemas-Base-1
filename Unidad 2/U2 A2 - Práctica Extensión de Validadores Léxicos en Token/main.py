from Scanner import Scanner
from Errorhandler import ErrorHandler
from ErrorrReporter import ErrorReporter


def probar_validadores(tokens):
    """Ejecuta pruebas sobre todos los métodos auxiliares de Token"""
    print("\n=== VALIDACIÓN DE MÉTODOS AUXILIARES DE TOKEN ===")

    # 1. Clasificación por categoría
    aritmeticos = [t for t in tokens if t.is_arithmetic_operator()]
    comparacion = [t for t in tokens if t.is_comparison_operator()]
    logicos = [t for t in tokens if t.is_logical_operator()]
    delimitadores = [t for t in tokens if t.is_delimiter()]
    agrupadores = [t for t in tokens if t.is_grouping()]
    cierres = [t for t in tokens if t.is_closing_keyword()]

    print(f"Operadores aritméticos ({len(aritmeticos)}): {[t.value for t in aritmeticos]}")
    print(f"Operadores de comparación ({len(comparacion)}): {[t.value for t in comparacion]}")
    print(f"Operadores lógicos ({len(logicos)}): {[t.value for t in logicos]}")
    print(f"Delimitadores ({len(delimitadores)}): {[t.value for t in delimitadores]}")
    print(f"Símbolos de agrupación ({len(agrupadores)}): {[t.value for t in agrupadores]}")
    print(f"Palabras clave de cierre ({len(cierres)}): {[t.value for t in cierres]}")

    # 2. Verificación de validadores individuales requeridos por la rúbrica
    validadores_esperados = {
        # Operadores aritméticos
        "+": lambda t: t.is_addition() and t.is_arithmetic_operator() and t.is_operator(),
        "-": lambda t: t.is_subtraction() and t.is_arithmetic_operator() and t.is_operator(),
        "*": lambda t: t.is_multiplication() and t.is_arithmetic_operator() and t.is_operator(),
        "/": lambda t: t.is_division() and t.is_arithmetic_operator() and t.is_operator(),
        "%": lambda t: t.is_modulo() and t.is_arithmetic_operator() and t.is_operator(),
        # Operadores de comparación
        "==": lambda t: t.is_equal() and t.is_comparison_operator() and t.is_operator(),
        "!=": lambda t: t.is_different() and t.is_comparison_operator() and t.is_operator(),
        "<": lambda t: t.is_less() and t.is_comparison_operator() and t.is_operator(),
        ">": lambda t: t.is_greater() and t.is_comparison_operator() and t.is_operator(),
        "<=": lambda t: t.is_less_equal() and t.is_comparison_operator() and t.is_operator(),
        ">=": lambda t: t.is_greater_equal() and t.is_comparison_operator() and t.is_operator(),
        # Operadores lógicos
        "y": lambda t: t.is_and() and t.is_logical_operator() and t.is_operator(),
        "o": lambda t: t.is_or() and t.is_logical_operator() and t.is_operator(),
        "!": lambda t: t.is_not() and t.is_logical_operator() and t.is_operator(),
        # Delimitadores
        ",": lambda t: t.is_comma() and t.is_delimiter(),
        ".": lambda t: t.is_dot() and t.is_delimiter(),
        ";": lambda t: t.is_semicolon() and t.is_delimiter(),
        ":": lambda t: t.is_colon() and t.is_delimiter(),
        # Símbolos de agrupación
        "(": lambda t: t.is_left_paren() and t.is_grouping(),
        ")": lambda t: t.is_right_paren() and t.is_grouping(),
        "{": lambda t: t.is_left_brace() and t.is_grouping(),
        "}": lambda t: t.is_right_brace() and t.is_grouping(),
        "[": lambda t: t.is_left_bracket() and t.is_grouping(),
        "]": lambda t: t.is_right_bracket() and t.is_grouping(),
        # Palabras clave de cierre
        "fin_si": lambda t: t.is_end_if() and t.is_closing_keyword() and t.is_keyword(),
        "fin_mientras": lambda t: t.is_end_while() and t.is_closing_keyword() and t.is_keyword(),
        "fin_para": lambda t: t.is_end_for() and t.is_closing_keyword() and t.is_keyword(),
        "fin_repetir": lambda t: t.is_end_repeat() and t.is_closing_keyword() and t.is_keyword(),
    }

    for lexema, validador in validadores_esperados.items():
        coincidencias = [t for t in tokens if validador(t)]
        assert len(coincidencias) >= 1, f"Fallo al validar el lexema: '{lexema}'"

    # Verificar que '=' sea asignación y no aritmético
    asignaciones = [t for t in tokens if t.is_assignment()]
    assert len(asignaciones) >= 1, "Fallo al validar el operador de asignación '='"
    assert all(not t.is_arithmetic_operator() for t in asignaciones), "'=' no debe clasificarse como aritmético"

    print("\nTodos los validadores léxicos (operadores, delimitadores, agrupadores y cierres) pasaron correctamente.")


def main():
    code = """
    // Prueba integral del analizador léxico y validadores de Token
    x = 10 + 5 - 2 * 4 / 2 % 3;
    lista = [1, 2, 3];
    bloque = {clave: valor};
    punto_ref = obj.prop;

    si (x == 10 y x != 0) o (!falso) entonces
        escribir("Condición cumplida")
    sino
        avanzar 100
    fin_si

    mientras (x < 20 y x <= 15)
        x = x + 1
    fin_mientras

    para (i = 0; i > -5; i = i - 1)
        si (i >= 0) entonces
            derecha 90
        fin_si
    fin_para

    repetir 4
        avanzar 50
    fin_repetir
    """

    print("--- INICIANDO ANÁLISIS LÉXICO ---")

    # 1. Instanciar el manejador de errores
    error_handler = ErrorHandler()

    # 2. Instanciar el Scanner pasando el error_handler
    scanner = Scanner(code, error_handler)

    # 3. Escanear tokens
    tokens = scanner.scan_tokens()

    # 4. Mostrar tokens reconocidos
    print("\n=== TOKENS GENERADOS ===")
    for token in tokens:
        print(token)

    # 5. Validar todos los métodos auxiliares de Token
    probar_validadores(tokens)

    # 6. Imprimir errores y advertencias formateados con contexto de código
    ErrorReporter.print_errors(
        error_handler.errores,
        error_handler.warnings,
        source_code=code
    )

    # 7. Resumen de estado
    if error_handler.has_errores:
        print("\nEl análisis léxico encontró errores. La ejecución posterior se ha detenido.")
    else:
        print("\nAnálisis léxico completado sin errores.")


if __name__ == "__main__":
    main()