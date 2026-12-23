import pytest
from src.client import gerar_resumo


def test_gerar_resumo_rejeita_texto_vazio():

    with pytest.raises(ValueError, match="O texto não pode estar vazio"):
        gerar_resumo("")

    with pytest.raises(ValueError, match="O texto não pode estar vazio"):
        gerar_resumo("    ")
