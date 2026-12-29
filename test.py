while True:
    stock = int(input("How many boxes? "))
    if stock > 10:
        print("available")
    elif stock > 0:
        print("low stock")
    else:
        print("out of stock, make order")
