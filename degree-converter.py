print("____Convert degrees____")
def main():
    t = float(input("Enter the Temperature: "))
    u = input("Enter the Unit of that Temperature: ").strip().upper()

    converted = converter(t, u)
    
    if u == "C":
        print(f"{t}°C in fehrenheit is {converted}°F")
    
    if u == "F":
        print(f"{t}°F in celcius is {converted}°C")
    


def converter(temp, unit):

    if unit == "C":
        return temp * (9/5) + 32
    elif unit == "F":
        return (temp - 32) * (5/9)
    else:
        return None

try:
    while True :
        main()
        break

except ValueError:
   print("Enter Valid term")
    
