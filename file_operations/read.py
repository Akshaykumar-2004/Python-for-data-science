# #eethu operation cheyydhalum first oru file reference indakanam.

# syntax for file reference >>>>
# var_name=open('argument1','argument2')
# argument1 >>> file path
# argument1 >>> mode of operation(r,w,a)

#reading a file in same package(nml read akkana file um nmde progaramum same pkge nte ullil aahnnekil path nte avde filename kodthamadhi)
f=open('data','r')
for i in f: #>>> for printing each item in file
    print(i)