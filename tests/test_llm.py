from src.llm import montar_prompt


def test_montar_prompt():
    texto = "Preciso solicitar meu histórico escolar"

    resultado = montar_prompt(texto)

    assert texto in resultado
    assert "Pedagógico" in resultado
    assert "Financeiro" in resultado
    assert "Documentos" in resultado
    assert "Matrícula" in resultado
    assert "Justificativa de Ausência" in resultado
    assert "Outros" in resultado