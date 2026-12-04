# f=open('abc.txt','r')
# d=f.read()
# print(d)
# print(type(d))
# f.close()
# print(f.readline)

# f=open('ABCD.txt','a')
# f.write('I am good in Evs')

# f=open('ABCD.txt','w')
# f.write('I am good in EVS')

# with open('abc.txt','r+') as f:
#    f.write('MI')
#    d=f.read()
#    f.write('KKR')
#    print(d)

# with open('abc.txt','w+') as f:
#     f.write('RCB won the 2 cups')
#     print(f.tell())
#     f.seek(0)
#     d=f.read()
#     print(d)

with open('abc.txt','a+') as f:
    print(f.tell())
    f.seek(19)
    d=f.readlines()
    # f.write('\n CSK won 5 cups')
    print(d)
    print(f.tell())