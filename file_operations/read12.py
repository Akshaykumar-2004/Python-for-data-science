#print:
#1. year above 2000 name,year,rating,duration

#2. 1975 name,rating,duration

#3. 1975-2000 release name,year,rating

#4. Relese year above 2000 and rating above 4 name,year,rating

#5. Rating below 3.5 movies name,rating,year

#6. Each year release movie count

f=open('D:\movies_cleaned_pandas.csv','r')
dic={}
for i in f:
    data=i.rstrip('\n').split(',')
    year=data[2]
    rate=data[3]
    # if year>'2000':
    #     print(data[1:])


    # if year=='1975':
    #     print(data[1::2])


    # if (year>'1975') and (year<'2000'):
    #     print(data[1:])


    # if (year>'2000') and (rate>'4'):
    #         print(data[1:])


    # if rate>'3.5':
    #       print(data[1:])

    

    if year not in dic:
        dic[year] = 1
    else:
        dic[year] += 1
print(dic)