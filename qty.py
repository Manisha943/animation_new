# prices=[230,3000,450,170]
# qty=[2,1,4,3]
# tot_amt=0
# print("Price\tQty\tAmt")
# for p,q in zip(prices,qty):
#      print(f"{p}\t{q}\t{p*q}")
#      tot_amt+=p*q
#      print("Total Bill:" ,tot_amt)


# lst=[101,"shalini",89,67,89,54,45]
# res=lst[2:]
# tot=sum(res)
# del(lst[2:])
# lst.append(tot)
# print(lst)

# lst=[1,2,4,5,7]
# lst1=list()
# lst1=lst1+lst
# lst[1]=9
# print(lst)
# print(lst1)
  

import random
ques=["2+2","3+3","4+4","5+5","6+6","7+7","8+8","9+9","10+10","1+1","11+11"]
quesppr=set()
print("QUESTION PAPER:")
while len(quesppr)!=5:
    r=random.choice(ques)
    quesppr.add(r)
print(quesppr)

# import random

# s = {
#     "Q1", "Q2", "Q3", "Q4", "Q5",
#     "Q6", "Q7", "Q8", "Q9", "Q10"
# }

# l = list(s)

# print("Question Paper")
# for i in range(5):
#     q = random.choice(l)
#     print(q)
#     l.remove(q)