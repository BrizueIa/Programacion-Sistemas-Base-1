from Scanner import Scanner
from error_handler import ErrorHandler
from error_reporter import ErrorReporter


def ejecutar_analisis(titulo: str, code: str):
    """Ejecuta el flujo completo de análisis léxico y reporte de errores."""
    print(f"\n--- {titulo} ---")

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

    # 5. Imprimir errores y advertencias formateados con contexto de código
    ErrorReporter.print_errors(
        error_handler.errores,
        error_handler.warnings,
        source_code=code
    )

    # 6. Resumen de estado
    if error_handler.has_errores:
        print("\nEl análisis léxico encontró errores. La ejecución posterior se ha detenido.")
    else:
        print("\nAnálisis léxico completado sin errores.")


def main():
    # Caso 1: Código correcto sin errores léxicos
    codigo_correcto = """si (x == 10) entonces
\tescribir("Hola\tmundo")
\tavanzar 100
fin_si"""

    # Caso 2: Código con errores léxicos (carácter desconocido, escape inválido, número inválido y cadena sin cerrar)
    codigo_con_errores = """si (x == 10) entonces
\tx = x + 1 @
\tescribir("Texto \q invalido")
\ty = 12abc
\tescribir("Cadena sin cerrar
fin_si"""

    ejecutar_analisis("CASO 1: CÓDIGO VÁLIDO", codigo_correcto)
    ejecutar_analisis("CASO 2: CÓDIGO CON ERRORES LÉXICOS", codigo_con_errores)


if __name__ == "__main__":
    main()
