
# try:
#     print(10/2)
# finally:
#     print('I am in finally block')

# print('I am good')

# try:
#     print('A')
#     raise Exception('I am in try Block')
#     print('B')
# except Exception as e:
#     print(e)
# else:
#     print(' I am in Else')

# def add():
#     try:
#         return 'Abc'
#     finally:
#         print('I am in finally')
# print(add())


# try:
#     print(10/0)
#     try:
#         print(10/0)
#     except Exception as e:
#         print('I am inner Exception',e)
# except Exception as e:
#     print('I am in outer exception=',e)


try:
    print(10//5)
except Exception as e:
    print(e)
else:
    print(10//0)

finally:
    print('I am in finally')