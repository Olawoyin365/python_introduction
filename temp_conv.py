#Input Temperature in Fahrenheit Degree(Call it Fahrenheit)
#Convert to Celcius and "paint" as Celcius using this formular "(fahrenheit - 32) * 5 / 9" 
#Display it in a user friendly such as The temperature is 20 degrees celcius

fahrenheit = eval(input("Enter the temperature: "))
celcius = (fahrenheit - 32) * 5 / 9
print(f"The temperature is {celcius} degrees celcius.")
if celcius < 10:
    message = "It's Cold, wear a sweater"
elif celcius >= 11 and celcius <= 17:
    message = "It's cool/mild, senator wear is fine"
elif celcius >= 18 and celcius <= 24:
    message = "it's warm, you can wear a short sleeve ankara"
else:
    message = "it's hot just wear singlet"
print(message)
