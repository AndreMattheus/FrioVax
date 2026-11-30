import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("participacao", Path(__file__).with_name("conferir-participacao.py"))
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)


class ParticipacaoTest(unittest.TestCase):
    def test_semanas_civis_que_intersectam_novembro(self):
        s = p.semanas()
        self.assertEqual([x["inicio"] for x in s],
                         ["2026-10-26", "2026-11-02", "2026-11-09", "2026-11-16", "2026-11-23", "2026-11-30"])
        self.assertEqual([x["parcial"] for x in s], [True, False, False, False, False, True])
        self.assertEqual(-(-len(s) // 2), 3)

    def test_intervalo_fechado_no_inicio_e_aberto_no_fim_em_fortaleza(self):
        self.assertTrue(p.na_sprint("2026-11-01T03:00:00Z"))
        self.assertFalse(p.na_sprint("2026-11-01T02:59:59Z"))
        self.assertTrue(p.na_sprint("2026-12-01T02:59:59Z"))
        self.assertFalse(p.na_sprint("2026-12-01T03:00:00Z"))
        self.assertTrue(p.no_preparo("2026-10-31T23:00:00-03:00"))

    def test_semana_usa_horario_de_fortaleza(self):
        # Domingo 29/11 às 23h em Fortaleza já é segunda 30/11 em UTC.
        self.assertEqual(p.semana("2026-11-30T02:00:00Z"), "2026-11-23")


if __name__ == "__main__":
    unittest.main()
