lines=[]
with open("27.txt",'r+') as file:
    lines=file.readlines()
    for i in range(len(lines)):
        if i%2==0:
            print(lines[i],end=' ')
