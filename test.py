while True:
    try:
        stock = int(input("How many boxes? "))
    except ValueError:
        print("Please type a number")
        continue
    if stock > 10:
        print("available")
    elif stock > 0:
        print("low stock")
    else:
        print("out of stock, make order")
