def converter_temperatura(valor: float, de_escala: str, para_escala: str) -> float:

    de_escala = de_escala.upper()
    para_escala = para_escala.upper()


    # Validação de escalas
    if de_escala not in ("KELVIN", "CELSIUS", "FAHRENHEIT") or para_escala not in ("KELVIN", "CELSIUS", "FAHRENHEIT"):
        raise ValueError ("Escala de temperatura inválida")
    
    if valor < 0 and de_escala == "KELVIN":
        raise ValueError("Temperatura em KELVIN não pode ser negativa")
    
    if de_escala == para_escala:
           temperatura = valor       
           return round(temperatura, 2) #round, arredonda o valor para duas casas decimais depois da virgula
    
    if de_escala == "KELVIN" and para_escala == "CELSIUS":
            temperatura = valor - 273.15
            return temperatura
    
    if de_escala == "KELVIN" and para_escala == "FAHRENHEIT":
            temperatura = (valor - 273.15) * 1.8 + 32
            return temperatura
    
    if de_escala == "CELSIUS" and para_escala == "KELVIN":
            temperatura = valor + 273.15
            return temperatura
    
    if de_escala == "CELSIUS" and para_escala == "FAHRENHEIT":
            temperatura = valor * 1.8 + 32
            return temperatura
    
    if de_escala == "FAHRENHEIT" and para_escala == "CELSIUS":
            temperatura = (valor - 32) / 1.8 
            return temperatura
    
    if de_escala == "FAHRENHEIT" and para_escala == "KELVIN":
            temperatura = (valor - 32) * 5/9 + 273.15
            return temperatura