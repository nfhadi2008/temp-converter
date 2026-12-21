try:
    celsius = float(input("Celsius: "))
except ValueError:
    print("Please enter a number, for example 25 or -3.5")
else:
    fahrenheit = celsius * 9 / 5 + 32
    print(f"{celsius} C = {fahrenheit:.1f} F")
