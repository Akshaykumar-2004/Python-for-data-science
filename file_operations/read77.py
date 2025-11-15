f=open('D:\distemp.unknown','r')
dic={}
for i in f:
    data=i.rstrip('\n').split(',')
    dis=data[0]
    temper=data[1]
    if dis not in dic:
        dic[dis]=temper
    else:
        old = dic[dis]
        if temper>old:
            dic[dis]=temper
for k,v in dic.items():
    print(k,":",v)

#printing only the districts with highest temperature. no duplicaTION





