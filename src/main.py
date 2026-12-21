# --------------------------------------------------- #
#         Module Under Developmenmt (build 0)         #
# --------------------------------------------------- #

from pathlib import Path
from datetime import datetime

from client.communicator import Communicator
from exception.handler import ExceptionHandler
from context.context_manager import context_collector
"""
test_cases = [
        # (Descrição, Data inicial, Data final, Deve ser válido?)

        # 1. Intervalos válidos
        ("Intervalo de 1 mês", "15/03/2000", "15/04/2000", True),
        ("Intervalo de 5 anos", "15/03/2000", "15/03/2005", True),
        ("Intervalo de 9 anos", "15/03/2000", "15/03/2009", True),
        ("Exatamente 10 anos", "15/04/2000", "15/04/2010", True),
        ("Espaços extras", "    15/04/2000     ", " 15/04/2010", True),

        # 2. Limites de 10 anos
        ("10 anos menos 1 dia", "15/04/2000", "14/04/2010", True),
        ("10 anos mais 1 dia", "15/04/2000", "16/04/2010", False),
        ("10 anos mais 1 mês", "15/04/2000", "15/05/2010", False),
        ("11 anos exatos", "15/04/2000", "15/04/2011", False),
        ("20 anos exatos", "15/04/2000", "15/04/2020", False),

        # 3. Anos bissextos
        ("29/02 em ano bissexto", "29/02/2020", "28/02/2025", True),
        ("10 anos com ano bissexto", "01/03/2000", "01/03/2010", True),
        ("10 anos + 1 dia com bissexto", "01/03/2000", "02/03/2010", False),
        ("Intervalo cruzando fevereiro bissexto", "28/02/2020", "01/03/2020", True),

        # 4. Valores ausentes
        ("Data inicial vazia", "", "15/04/2010", False),
        ("Data final vazia", "15/03/2000", "", False),
        ("Ambas vazias", "", "", False),
        ("Data inicial None", None, "15/04/2010", False),
        ("Data final None", "15/03/2000", None, False),
        ("Ambas None", None, None, False),

        # 5. Tipos incorretos
        ("Tipo inteiro", 12345678, "15/04/2010", False),
        ("Tipo lista", ["15/03/2000"], "15/04/2010", False),
        ("Tipo float", 15.032000, "15/04/2010", False),
        ("Tipo booleano", True, "15/04/2010", False),
        ("Tipo dicionário", {"date": "15/03/2000"}, "15/04/2010", False),

        # 6. Formatos incorretos
        ("Separador incorreto", "15-03-2000", "15/04/2010", False),
        ("Formato YYYY/MM/DD", "2000/03/15", "15/04/2010", False),
        ("Dia/mês sem zeros", "1/3/2000", "15/04/2010", False),
        ("Ano com dois dígitos", "15/03/00", "15/04/2010", False),
        ("Caracteres adicionais", "15/03/2000abc", "15/04/2010", False),
        ("Separadores misturados", "15/03-2000", "15/04/2010", False),

        # 7. Datas inexistentes
        ("Data inexistente", "31/02/2025", "15/04/2025", False),
        ("Ano não bissexto", "29/02/2025", "15/04/2025", False),
        ("Abril com 31 dias", "31/04/2025", "15/05/2025", False),
        ("Dia zero", "00/01/2025", "15/04/2025", False),
        ("Mês 13", "01/13/2025", "15/04/2025", False),
        ("Ano zero", "01/01/0000", "15/04/2025", False),

        # 8. Intervalos inválidos
        ("Intervalo invertido", "15/04/2010", "15/03/2000", False),
        ("Intervalo invertido de 1 dia", "16/04/2010", "15/04/2010", False),
        ("Datas futuras", "31/12/2099", "31/12/2099", False),
        ("Data final futura", "15/10/2026", "31/12/2099", False),

        # 9. Casos especiais
        ("Datas iguais", "15/03/2000", "15/03/2000", True),
        ("Intervalo de 1 dia", "15/03/2000", "16/03/2000", True),
        ("Intervalo válido recente", "12/11/2025", "15/10/2026", True),

        # 10. Último caso válido
        ("Intervalo válido final", "01/01/2015", "01/01/2025", True),
    ]

def run_tests():
    passed = 0
    failed = 0
    report = []

    def write_line(message=""):
        print(message)
        report.append(message)

    write_line("=" * 80)
    write_line("SELIC API - AUTOMATED TEST REPORT")
    write_line("=" * 80)
    write_line(f"Execution date: {datetime.now():%d/%m/%Y %H:%M:%S}")
    write_line(f"Total test cases: {len(test_cases)}")
    write_line()

    for index, (description, start_date, end_date, expected_valid) in enumerate(
        test_cases, start=1
    ):
        handler = ExceptionHandler()
        token = context_collector.set(handler)

        exception = None
        result = None

        try:
            communicator = Communicator()
            result = communicator.get_selic(start_date, end_date)
            errors = handler.get_errors()

        except Exception as error:
            exception = error
            errors = handler.get_errors()

        finally:
            context_collector.reset(token)

        actual_valid = len(errors) == 0 and exception is None

        success = (
            actual_valid == expected_valid
            and exception is None
        )

        if success:
            passed += 1
        else:
            failed += 1

        status = "PASS" if success else "FAIL"

        write_line("-" * 80)
        write_line(f"TEST CASE #{index:02d} - {description}")
        write_line("-" * 80)
        write_line(f"Status          : {status}")
        write_line(f"Start date      : {start_date!r}")
        write_line(f"End date        : {end_date!r}")
        write_line(f"Expected result : {'VALID' if expected_valid else 'INVALID'}")
        write_line(f"Actual result   : {'VALID' if actual_valid else 'INVALID'}")
        write_line(f"Errors          : {errors!r}")
        write_line(f"Result type     : {type(result).__name__}")

        if exception:
            write_line(
                f"Exception       : "
                f"{type(exception).__name__}: {exception}"
            )
        else:
            write_line("Exception       : None")

        write_line()

    # Final summary
    write_line("=" * 80)
    write_line("TEST EXECUTION SUMMARY")
    write_line("=" * 80)
    write_line(f"Total tests : {len(test_cases)}")
    write_line(f"Passed      : {passed}")
    write_line(f"Failed      : {failed}")
    write_line(f"Success rate: {passed / len(test_cases) * 100:.2f}%")
    write_line("=" * 80)

    # Save report in the same directory as this Python script
    report_path = Path(__file__).resolve().parent / "selic_test_report.txt"

    report_path.write_text(
        "\n".join(report) + "\n",
        encoding="utf-8"
    )

    print(f"\nReport saved to: {report_path}")

run_tests()
"""


if __name__ == "__main__":
    
    handler = ExceptionHandler()
    token = context_collector.set(handler)
    classe = Communicator()
    
    classe.get_ipca("0/2026", "07/2026")
    origin_path: str = "https://servicodados.ibge.gov.br/api/v3/agregados"
    pass