f=open('D:\customer1.txt','r')
dic={}
for i in f:
    data=i.rstrip('\n').split(',')
    age=data[3]
    loc=data[-1]
    job=data[-2]
    # if age>'50':
    #   print(data[1:5])
    # if loc == 'india' and age > '50':
    #     print(data[1:4])
    # if job=='Doctor':
    #     print(data)
    # if loc=='uk':
    #     print(data)
    # if loc =='us' and age<'30':
    #     print(data)

    #WORD COUNT total no of jobs each
    if job not in dic:
        dic[job]=1
    else:
        dic[job]+=1
print(dic)

#for printing keyvalue pairs only
for k,v in dic.items():
    print(k,":",v)
