a=12
def add(a,b):
    print(f'addition={a+b}')
add(12,4)
def sub(a,b):
    print(f'Subtraction={a-b}')
sub(12,3)


#WAP to reverse the list without using slicing and recursion
# li=[10,20,30,40,50]
# rev=[]
# for i in li:
#     rev.insert(0,i)
# print(rev)

# li=[10,20,30,40,50]
# right=0
# print(li)
# left=len(li)-1
# while left>right:
#     li[left],li[right]=li[right],li[left]
#     left-=1
#     right+=1
# print(li)s = "python"

# A='python'
# li = list(A)
# i = 0
# j = len(li) - 1
# while i < j:
#     temp = li[i]
#     li[i] = li[j]
#     li[j] = temp
#     i += 1
#     j -= 1
# print("".join(li))

# A = "python"
# rev = ""
# for i in A:
#     rev = i + rev
# print(rev)

# str='Python'
# rev=''
# print(str)
# for i in str:
#     rev=i+rev
# print(rev)

# I am Good 
#output:good I am
a= "I am Good"
li = a.split()
rev=''
for i in li:
    rev=i+' '+rev
print(rev)
