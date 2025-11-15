#first method for importing

# import functions.module
# data=functions.module.mul(50,4)
# print(data)
# dat1=functions.module.add(5,7)
# print(dat1)

#anoter method for imporitng
# * defines that all the files(fns) inside the module is imported
#better method:
from functions.module import *
data=add(40,4)
print(data)

#syntax >>> from packagename.modulename import functionname