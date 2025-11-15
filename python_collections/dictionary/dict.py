# dict is collection of items
# it is represented by key value pairs

dic={} #empty dictionary
dic1={'id':1,'fname':'Vinay','Lname':'ak','pro':'Bigdata','salary':1500}
print(dic1)
print(dic1['pro'])#>>> value kitaan key use akkaam


for i in dic1:
   print(i,":",dic1[i]) #>>> to iterate thorugh dict...i matram aahnel only key print aakum
   #dic1[i] matram kodthal values mtrm print aakum

dic1['Lname']='kk'#>>> update values
dic1['marks']=445 #>>>> addin new key value pair
print(dic1)
print('marks' in dic1) #checking if present or not


#support hetrogenous data
#NOT indexed BUT ordered
#do not support duplicate keys
#alllow duplicate values
#mutable