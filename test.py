stock = int(input("How many boxes? "))
if stock > 20 :
    print("available")
elif stock < 10 :
    print ("low stock")
else:
    print("out of stock, make order")