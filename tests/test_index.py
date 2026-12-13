"""Critérios de aceite do ticket "Criar página inicial simples"."""

import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
INDEX = RAIZ / "index.html"


class TestPaginaInicial(unittest.TestCase):
    def test_index_html_existe_na_raiz(self):
        self.assertTrue(INDEX.is_file(), "index.html não existe na raiz do repositório")

    def test_pagina_mostra_a_saudacao(self):
        if not INDEX.is_file():
            self.fail("index.html não existe na raiz do repositório")
        conteudo = INDEX.read_text(encoding="utf-8")
        self.assertIn("Olá, BeeverForge", conteudo,
                      'a página não contém o texto "Olá, BeeverForge"')


if __name__ == "__main__":
    unittest.main()
