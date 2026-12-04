# WAP accept 2 number from user and perform division of it.
# num1=int(input('Enter num1='))
# num2=int(input('ENter num2='))
# res=num1//num2
# print(res)

try:
    num1=int(input('Enter num1='))
    num2=int(input('ENter num2='))
    res=num1//num2
    print(res)
except ZeroDivisionError as e:
    print(f" Zero Division Error {e}")
except ValueError as v:
    print(f" Value Error {v}")
except Exception as e:
    print(f" Exception {e}")
else:
    print('I am in Else Block')
finally:
    print('I am in Finally Block')