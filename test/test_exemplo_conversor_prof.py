import pytest
from conversor.conversores_temp import converter_temperatura 

# Usando parametraize
@pytest.mark.parametrize (
        "valor, de_escala, para_escala, espero",
        [
            (32, "KELVIN" , "CELSIUS" , -241.15),
            (32, "KELVIN" , "FAHRENHEIT" , -402.07),
            (32, "CELSIUS" , "KELVIN" , 305.15),
            (32, "CELSIUS" , "FAHRENHEIT" , 89.6),
            (32, "FAHRENHEIT" , "CELSIUS" , 0),
            (32, "FAHRENHEIT" , "KELVIN" , 273.15),
            (32, "KELVIN" , "KELVIN" , 32),
            (32, "CELSIUS" , "CELSIUS" , 32),
            (32, "FAHRENHEIT" , "FAHRENHEIT" , 32),
            (32, "kelvin" , "celsius" , -241.15),
            (32, "celsiuS" , "FaHReNhEIT" , 89.6)
        ],
        ids = ["Kelvin para Celsius",
               "Kelvin para Fahrenheit",
               "Celsius para kelvin",
               "Celsius para Fahrenheit",
               "Fahrenheit para Celsius",
               "Fahrenheit para Kelvin",
               "Kelvin para Kelvin",
               "Celsius para Celsius",
               "Fahrenheit para Fahrenheit",
               "Tudo com letras minusculas",
               "Letras minusculas e maisculas juntas"
        ]
)

def test_converter_temperatura_caminho_feliz(valor, de_escala, para_escala, espero):

    resultado = converter_temperatura(valor, de_escala, para_escala)

    # Para aproximar o valor é o pytest(espero,0.1)
    assert resultado == pytest.approx(espero,0.01)


# TESTE ERRO - Passando um valor errado no DE_ESCALA
def test_converter_temperatura_valor_errado_de_escala():
    with pytest.raises(ValueError, match="Escala de temperatura inválida"):
        converter_temperatura(32, "Abobrinha", "KELVIN")


# ERRO COM PARAMETRIZE
@pytest.mark.parametrize("valor, de_escala, para_escala, tipo_erro, texto_erro", 
                        [
                            # Testando valores incorretos 
                            (100, "abobrinha", "CELSIUS", ValueError, "Escala de temperatura inválida"),
                            (100, "KELVIN", "", ValueError, "Escala de temperatura inválida"),
                            (100, "", "", ValueError, "Escala de temperatura inválida"),
                            (-10, "KELVIN", "CELSIUS", ValueError, "Temperatura em KELVIN não pode ser negativa")
                        ],
                        ids=["Valor incorreto em de_escala",
                             "Valor incorreto em para_escala",
                             "Valor incorreto em ambas escalas",
                             #Testando valores negativos para KELVIN
                             "Valor incorreto para Kelvin"
                            ]       
                    )

def test_converter_temperatura_caminho_infeliz(valor, de_escala, para_escala, tipo_erro, texto_erro):
    with pytest.raises(tipo_erro, match=texto_erro):
        converter_temperatura(valor, de_escala, para_escala)