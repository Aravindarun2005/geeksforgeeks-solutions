n=int(input("Enter the no of elements:"))
l=[]
for i in range(n):
    no=int(input("Enter the "+str(i)+"th element:"))
    l.append(no)
count=0
track=[]
for i in range(n):
    if(l[i] in track):
        continue
    for j in range(i,n):
        if(l[i]==l[j]):
            count+=1
    print(str(l[i])+" appears "+str(count)+"times")
    count=0
    track.append(l[i])

