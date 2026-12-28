# --------------------------------------------------- #
#         Module Under Developmenmt (build 0)         #
# --------------------------------------------------- #

from pathlib import Path
from datetime import datetime

from client.communicator import Communicator
from exception.handler import ExceptionHandler
from context.context_manager import context_collector

"""
##To delete:
from datetime import datetime, date, time, timedelta
from decimal import Decimal
from fractions import Fraction

##To delete:
class CustomString(str):
    pass

class CustomDate:
    def __str__(self):
        return "12/1979"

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
        ("Ambas None", None, None, True),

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
    write_line("TAXA SELIC - AUTOMATED TEST REPORT")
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

run_tests()"""

"""  
test_cases = [
    # (Descrição, Data inicial, Data final, Deve ser válido?)

    # 1. Intervalos válidos
    ("Intervalo de 1 mês", "07/2007", "08/2007", True),
    ("Intervalo de 6 meses", "01/2020", "07/2020", True),
    ("Intervalo de 1 ano", "01/2020", "01/2021", True),
    ("Intervalo de 5 anos", "01/2015", "01/2020", True),
    ("Intervalo de 10 anos", "01/2010", "01/2020", True),
    ("Intervalo de 15 anos", "01/2008", "01/2023", True),
    ("Intervalo de 20 anos", "01/2000", "01/2020", True),
    ("Intervalo de 40 anos", "01/1980", "01/2020", True),
    ("Intervalo completo", "12/1979", "11/2026", True),
    ("Espaços extras", "   12/1979   ", " 11/2026 ", True),

    # 2. Limites do período disponível
    ("Primeiro mês disponível", "12/1979", "12/1979", True),
    ("Último mês disponível", "11/2026", "11/2026", True),
    ("Um mês antes do início", "11/1979", "11/2026", False),
    ("Um ano antes do início", "12/1978", "11/2026", False),
    ("Um mês após o fim", "12/1979", "01/2027", False),
    ("Um ano após o fim", "12/1979", "11/2027", False),
    ("Ambas antes do início", "01/1970", "01/1975", False),
    ("Ambas após o fim", "01/2027", "12/2027", False),

    # 3. Transições de ano e anos bissextos
    ("Dezembro para janeiro", "12/2020", "01/2021", True),
    ("Janeiro para dezembro", "01/2020", "12/2020", True),
    ("Transição 1979-1980", "12/1979", "01/1980", True),
    ("Transição 2007-2008", "12/2007", "01/2008", True),
    ("Transição 2025-2026", "12/2025", "01/2026", True),
    ("Fevereiro bissexto", "02/2020", "03/2020", True),
    ("Fevereiro não bissexto", "02/2021", "03/2021", True),

    # 4. Valores ausentes
    ("Data inicial vazia", "", "11/2026", False),
    ("Data final vazia", "12/1979", "", False),
    ("Ambas vazias", "", "", False),
    ("Data inicial None", None, "11/2026", False),
    ("Data final None", "12/1979", None, False),
    ("Ambas None", None, None, False),

    # 5. Tipos numéricos
    ("Inteiro positivo", 122000, "11/2026", False),
    ("Inteiro negativo", -122000, "11/2026", False),
    ("Inteiro zero", 0, "11/2026", False),
    ("Float positivo", 12.1979, "11/2026", False),
    ("Float negativo", -12.1979, "11/2026", False),
    ("Float zero", 0.0, "11/2026", False),
    ("Float infinito", float("inf"), "11/2026", False),
    ("Float negativo infinito", float("-inf"), "11/2026", False),
    ("Float NaN", float("nan"), "11/2026", False),
    ("Número complexo", 12 + 1979j, "11/2026", False),

    # 6. Tipos booleanos
    ("Booleano True", True, "11/2026", False),
    ("Booleano False", False, "11/2026", False),
    ("Booleano na data final", "12/1979", True, False),

    # 7. Coleções
    ("Lista", ["12/1979"], "11/2026", False),
    ("Lista vazia", [], "11/2026", False),
    ("Tupla", ("12/1979",), "11/2026", False),
    ("Tupla vazia", (), "11/2026", False),
    ("Dicionário", {"date": "12/1979"}, "11/2026", False),
    ("Dicionário vazio", {}, "11/2026", False),
    ("Set", {"12/1979"}, "11/2026", False),
    ("Set vazio", set(), "11/2026", False),
    ("FrozenSet", frozenset({"12/1979"}), "11/2026", False),
    ("Range", range(12), "11/2026", False),

    # 8. Tipos binários
    ("Bytes", b"12/1979", "11/2026", False),
    ("Bytearray", bytearray(b"12/1979"), "11/2026", False),
    ("Memoryview", memoryview(b"12/1979"), "11/2026", False),

    # 9. Objetos de data e hora
    ("Datetime", datetime(1979, 12, 1), "11/2026", False),
    ("Date", date(1979, 12, 1), "11/2026", False),
    ("Time", time(12, 30), "11/2026", False),
    ("Timedelta", timedelta(days=30), "11/2026", False),

    # 10. Outros tipos
    ("Objeto genérico", object(), "11/2026", False),
    ("Ellipsis", Ellipsis, "11/2026", False),
    ("NotImplemented", NotImplemented, "11/2026", False),
    ("Função lambda", lambda: "12/1979", "11/2026", False),
    ("Gerador", (x for x in range(3)), "11/2026", False),

    # 11. Tipos numéricos especiais
    ("Decimal", Decimal("12.1979"), "11/2026", False),
    ("Fraction", Fraction(12, 1979), "11/2026", False),

    # 12. Tipos em posições diferentes e objetos personalizados
    ("String válida na inicial", "12/1979", "11/2026", True),
    ("String válida na final", "01/2020", "11/2026", True),
    ("Inteiro na data final", "12/1979", 112026, False),
    ("Lista na data final", "12/1979", ["11/2026"], False),
    ("Tipos incorretos em ambas", 121979, 112026, False),
    ("Subclasse de string", CustomString("12/1979"), "11/2026", True),
    ("Objeto com __str__", CustomDate(), "11/2026", False),

    # 13. Formatos incorretos
    ("Separador hífen", "12-1979", "11/2026", True),
    ("Separador ponto", "12.1979", "11/2026", False),
    ("Separador espaço", "12 1979", "11/2026", False),
    ("Separador duplo", "12//1979", "11/2026", False),
    ("Sem separador", "121979", "11/2026", False),
    ("Formato YYYY/MM", "1979/12", "11/2026", False),
    ("Mês sem zero", "1/2020", "11/2026", False),
    ("Ano com dois dígitos", "12/79", "11/2026", False),
    ("Ano com cinco dígitos", "12/01979", "11/2026", False),
    ("Dia incluído", "01/12/1979", "11/2026", False),
    ("Hora incluída", "12/1979 00:00", "11/2026", False),
    ("Separadores misturados", "12-1979/01", "11/2026", False),

    # 14. Meses e anos inválidos
    ("Mês zero", "00/2020", "11/2026", False),
    ("Mês 13", "13/2020", "11/2026", False),
    ("Mês 99", "99/2020", "11/2026", False),
    ("Mês negativo", "-1/2020", "11/2026", False),
    ("Ano zero", "01/0000", "11/2026", False),
    ("Ano negativo", "01/-2020", "11/2026", False),
    ("Ano alfabético", "01/ABCD", "11/2026", False),
    ("Mês alfabético", "AB/2020", "11/2026", False),
    ("Mês misturado", "0A/2020", "11/2026", False),
    ("Ano misturado", "01/20AB", "11/2026", False),

    # 15. Caracteres especiais e Unicode
    ("Espaço interno no mês", "1 2/1979", "11/2026", True),
    ("Espaço interno no ano", "12/19 79", "11/2026", True),
    ("Tabulação interna", "12/\t1979", "11/2026", False),
    ("Quebra de linha interna", "12/\n1979", "11/2026", False),
    ("Caracteres adicionais", "12/1979abc", "11/2026", False),
    ("Prefixo adicional", "abc12/1979", "11/2026", False),
    ("Caracteres especiais", "@12/1979", "11/2026", False),
    ("Emoji", "12/1979😀", "11/2026", False),
    ("Dígitos arábicos", "١٢/١٩٧٩", "11/2026", False),
    ("Dígitos fullwidth", "１２/１９７９", "11/2026", False),
    ("String com NULL", "12/1979\x00", "11/2026", False),

    # 16. Intervalos cronologicamente inválidos
    ("Mesmo ano, mês invertido", "12/2020", "01/2020", False),
    ("Anos invertidos", "01/2025", "01/2020", False),
    ("Intervalo invertido de 1 mês", "02/2020", "01/2020", False),
    ("Intervalo completo invertido", "11/2026", "12/1979", False),
    ("Ano maior com mês menor", "01/2021", "12/2020", False),
    ("Datas iguais", "05/2020", "05/2020", True),

    # 17. Fronteiras do período
    ("Limite inferior exato", "12/1979", "01/1980", True),
    ("Limite superior exato", "10/2026", "11/2026", True),
    ("Um mês antes do mínimo", "11/1979", "12/1979", False),
    ("Um mês após o máximo", "12/2026", "01/2027", False),
    ("Ambos fora do limite inferior", "01/1970", "11/1979", False),
    ("Ambos fora do limite superior", "12/2026", "01/2027", False),
    ("Intervalo ultrapassa ambos limites", "11/1979", "12/2026", False),

    # 18. Strings vazias e espaços
    ("Somente espaços", "     ", "11/2026", False),
    ("Somente tabulações", "\t\t", "11/2026", False),
    ("Somente quebras de linha", "\n\n", "11/2026", False),
    ("Espaços nas duas datas", "   ", "   ", False),
    ("Espaço entre mês e separador", "12 /1979", "11/2026", True),
    ("Espaço entre separador e ano", "12/ 1979", "11/2026", True),

    # 19. Entradas excessivamente longas
    ("String de 100 caracteres", "1" * 100, "11/2026", False),
    ("String de 1000 caracteres", "1" * 1000, "11/2026", False),
    ("Ano com 100 dígitos", "12/" + "1" * 100, "11/2026", False),
    ("Mês com 100 dígitos", "1" * 100 + "/2020", "11/2026", False),
    ("Data válida com sufixo longo", "12/1979" + "A" * 1000, "11/2026", False),

    # 20. Interpretação incorreta
    ("Data com sinal positivo", "+12/1979", "11/2026", False),
    ("Ano com sinal positivo", "12/+1979", "11/2026", False),
    ("Mês decimal", "12.0/1979", "11/2026", False),
    ("Ano decimal", "12/1979.0", "11/2026", False),
    ("Notação científica", "12/1.979e3", "11/2026", False),
    ("Data com aspas", '"12/1979"', "11/2026", False),
    ("Data com colchetes", "[12/1979]", "11/2026", False),
    ("Duas datas concatenadas", "12/197901/1980", "11/2026", False),
    ("Data duplicada", "12/1979/12/1979", "11/2026", False),
]


def run_tests():
    passed = 0
    failed = 0
    report = []

    def write_line(message=""):
        print(message)
        report.append(message)

    write_line("=" * 80)
    write_line("IPCA - AUTOMATED TEST REPORT")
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
            result = communicator.get_ipca(start_date, end_date)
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
    report_path = Path(__file__).resolve().parent / "ipca_test_report.txt"

    report_path.write_text(
        "\n".join(report) + "\n",
        encoding="utf-8"
    )

    print(f"\nReport saved to: {report_path}")

run_tests()
"""

"""
if __name__ == "__main__":
    
    handler = ExceptionHandler()
    token = context_collector.set(handler)
    classe = Communicator()
    
    classe.get_ipca("12/1979", "08/2026")
    origin_path: str = "https://servicodados.ibge.gov.br/api/v3/agregados"
    pass
"""
## Add a validation for the exchange rate on which the range informed by the user should be greater than 07/01/1985 01/07/1994 (Because of the Brazilian currency before the "Plano Real" period).
## Some information could be missing after 07/01/1985 and before the respective date. 