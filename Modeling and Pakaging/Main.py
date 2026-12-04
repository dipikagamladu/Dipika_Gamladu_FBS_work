#1. DIrect import
import MyPackage.Module1
import MyPackage.Module2
MyPackage.Module1.greet('Ashwini','Wellcome')
MyPackage.Module2.add(12,2)

#2. From PackageName.Modulename import member
# from MyPackage.Module1.import greet
# greet('Sachin','Good Morning')

#3.  From PackageName.Modulename import members
# from MyPackage.Module2 import add,data
# add(12,3)
# print(data)

#.  From PackageName.Modulename import all
# from MyPackage.Module2 import*
# add(12,3)
# print(data)

# Alice Name
# import MyPackage.Module1 as m1
# import MyPackage.Module2 as m2
# m2.add(9,1)
# print(m2.data)
