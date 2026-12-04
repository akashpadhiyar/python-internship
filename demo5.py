tableno = int(input("Enter Table Number"))
startno = int(input("Start No"))
endno = int(input("End No"))
for i in range(startno,endno):
    print(tableno,"*",i,"=",tableno*i)
