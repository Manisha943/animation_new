# st=input("Enter string")
# for c in st:
#     if st.count(c)==1:
#         print(f"{c} occurs only once")
#         break
# else:
#     print("All chars are repeating")

# st=input("Enter string")
# res=""
# for c in st:
#     if c not in res:
#         res+=c
# print(res)

st=input("Enter STring")
res=""
for idx in range(0,len(st),2):
    res=res+st[idx]*int(st[idx+1])
print(res)
