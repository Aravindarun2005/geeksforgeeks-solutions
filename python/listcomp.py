n=int(input("Enter the no of elements:"))
l=[]
print("Enter the elements:")
for i in range(n):
    ele=input()
    l.append(ele)
newlist=[st[0] for st in l]
print(newlist)
'''sqlist=[j if j<10 else 100 for j in l]
print(sqlist)'''

    