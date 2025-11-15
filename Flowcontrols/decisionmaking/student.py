cls= int(input("enter no of classes held"))
attend_cls = int(input("enter attend classes"))
percent = (attend_cls/cls)*100
if(percent>75):
    print("eligible to sit because have attendence of",percent)
else:
    print("not eligible")