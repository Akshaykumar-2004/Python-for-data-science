f=open('frruits','r')
ff=open('copyfruits','w')
for i in f:
    if i.rstrip('\n') != 'apple':
        ff.write(i)