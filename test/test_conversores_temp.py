import pytest
from conversor.conversores_temp import converter_temperatura 

# Todas as 6 conversões possíveis 

# if de_escala == "KELVIN" and para_escala == "CELSIUS":
def test_KELVIN_para_CELSIUS():

    # executo o código 
    resultado = converter_temperatura( 300 , "KELVIN" , "CELSIUS")

    # checo a saída
    assert resultado == pytest.approx(26.85,0.01)


#if de_escala == "KELVIN" and para_escala == "FAHRENHEIT":
def test_KELVIN_para_FAHRENHEIT():

    # executo o código 
    resultado = converter_temperatura( 300 , "KELVIN", "FAHRENHEIT")

    # checo a saída
    assert resultado == pytest.approx(80.33,0.01)


#if de_escala == "CELSIUS" and para_escala == "KELVIN":
def test_celsius_para_kelvin():

    # executo o código 
    resultado = converter_temperatura( 300 , "CELSIUS", "KELVIN")

    # checo a saída
    assert resultado == pytest.approx(573.15,0.01)


#if de_escala == "CELSIUS" and para_escala == "FAHRENHEIT":
def test_CELSIUS_para_FAHRENHEIT():

    # executo o código 
    resultado = converter_temperatura( 300 , "CELSIUS", "FAHRENHEIT")

    # checo a saída
    assert resultado == pytest.approx(572.00,0.01)


#if de_escala == "FAHRENHEIT" and para_escala == "CELSIUS":
def test_FAHRENHEIT_para_CELSIUS():

    # executo o código 
    resultado = converter_temperatura( 300 , "FAHRENHEIT", "CELSIUS")

    # checo a saída
    assert resultado == pytest.approx(148.89,0.01)


#if de_escala == "FAHRENHEIT" and para_escala == "KELVIN":
def test_FAHRENHEIT_para_KELVIN():

    # executo o código 
    resultado = converter_temperatura( 300 , "FAHRENHEIT", "KELVIN")

    # checo a saída
    assert resultado == pytest.approx(422.04,0.01)


# Escalas Invalidas
def test_erro_para_escalas_inválidas():
    with pytest.raises(ValueError, match="Escala de temperatura inválida"):
        converter_temperatura (300, "FAHRENHEIT", "KELVI")

# Kelvin Negativo
def test_kelvin_negativo():
    with pytest.raises(ValueError, match="Temperatura em KELVIN não pode ser negativa"):
        converter_temperatura (-9, "KELVIN", "FAHRENHEIT")

# Mesmas escalas

# Celsius
def test_mesma_escala_CELSIUS():
    # executo o código 
    resultado = converter_temperatura( 300 , "CELSIUS", "CELSIUS")

    # checo a saída
    assert resultado == pytest.approx(300.00,0.01)


# FAHRENHEIT
def test_mesma_escala_FAHRENHEIT():
    # executo o código 
    resultado = converter_temperatura( 300 , "FAHRENHEIT", "FAHRENHEIT")

    # checo a saída
    assert resultado == pytest.approx(300.00,0.01)


# Kelvin
def test_mesma_escala_KELVI():
    # executo o código 
    resultado = converter_temperatura( 300 , "KELVIN", "KELVIN")

    # checo a saída
    assert resultado == pytest.approx(300.00,0.01)


