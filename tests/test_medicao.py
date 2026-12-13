"""Validação de medições com dados fictícios, sem gerar gráficos."""
import ast
import math
import unittest
from datetime import datetime
from pathlib import Path


def carregar_validador():
    arquivo = Path(__file__).resolve().parents[1] / "PINTURA-DIA-E-NOITE.py"
    arvore = ast.parse(arquivo.read_text(encoding="utf-8-sig"))
    funcao = next(n for n in arvore.body if isinstance(n, ast.FunctionDef) and n.name == "validar_medicao")
    scope = {"datetime": datetime, "math": math}
    exec(compile(ast.Module(body=[funcao], type_ignores=[]), str(arquivo), "exec"), scope)
    return scope["validar_medicao"]


class TestMedicao(unittest.TestCase):
    def test_registro_valido(self):
        validar = carregar_validador()
        self.assertEqual(validar("01/12/2026, DEMO-A, 82.5"), ("01/12/2026", "DEMO-A", 82.5))

    def test_rejeita_valores_nao_finitos(self):
        validar = carregar_validador()
        for valor in ("NaN", "inf", "-inf", "1e999"):
            with self.subTest(valor=valor):
                with self.assertRaises(ValueError):
                    validar(f"01/12/2026, DEMO-A, {valor}")

    def test_rejeita_campos_invalidos(self):
        validar = carregar_validador()
        for linha in ("31/02/2026, DEMO-A, 82", "01/12/2026, , 82", "01/12/2026, DEMO-A, texto", "incompleto"):
            with self.subTest(linha=linha):
                with self.assertRaises(ValueError):
                    validar(linha)


if __name__ == "__main__":
    unittest.main()
