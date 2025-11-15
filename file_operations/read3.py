f=open('D:\datasciencepython\Flowcontrols\sampleforreadingfile','r')
dic={}
for i in f:
    data=i.rstrip('\n').split(' ')