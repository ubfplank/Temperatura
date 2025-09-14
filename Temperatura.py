def celsius_para_fahrenheit(c):
    return (c * 9/5) + 32

def celsius_para_kelvin(c):
    return c + 273.15

c = float(input("Digite a temperatura em Celsius: "))
print("Fahrenheit:", celsius_para_fahrenheit(c))
print("Kelvin:", celsius_para_kelvin(c))
