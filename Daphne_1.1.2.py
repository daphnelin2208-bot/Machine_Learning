#
#Daphne,2026/2/25
#Daphne_Hellp. py
#print Hello
#
purchase_amount = 100
discount_a=purchase_amount*0.1 
discount_b=purchase_amount*0.05
discount_c=0

if purchase_amount >= 500:
    print ("Discount=", discount_a)
elif purchase_amount <500 and purchase_amount>=200 :
    print ("Discount=", discount_b)
else:
    print("Discount=", discount_c)