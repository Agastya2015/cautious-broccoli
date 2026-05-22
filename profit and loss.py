a = float(input("Kindly enter the actual product price: "))
s = float(input("Kindly enter the the sales amount: "))

if s > a:
    amt = s - a
    print("Total profit = {0}".format(amt))
else:
    print("NO PROFIT!!!😭😭😭")