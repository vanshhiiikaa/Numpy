prices = [100,200,300,400]
discount = 10 # 10% discount
finalprices = []

for price in prices:
    finalprice = price - (price * discount/100)
    finalprices.append(finalprice)

print(finalprices)