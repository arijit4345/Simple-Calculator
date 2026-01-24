def add(expr):
    a, b = expr.split("+")
    return int(a) + int(b)

def diff(expr):
    a, b = expr.split("-")
    return int(a) - int(b)

def mult(expr):
    a, b = expr.split("*")
    return int(a) * int(b)

def div(expr):
    a, b = expr.split("/")
    return int(a) / int(b)


print("--------- CALCULATOR ---------")

while True:
    e = input(">>> ").replace(" ", "")

    if e == "x":
        print("Exiting...")
        break

    try:
        if "+" in e:
            print(add(e))
        elif "-" in e:
            print(diff(e))
        elif "*" in e:
            print(mult(e))
        elif "/" in e:
            print(div(e))
        else:
            print("Invalid expression")

    except ValueError:
        print("Invalid numbers")

    except ZeroDivisionError:
        print("Can't divide by zero")

    except Exception as e:
        print(e)


