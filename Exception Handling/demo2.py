from user_define import MYException
try:
    num1=int(input('Enter num1='))
    num2=int(input('ENter num2='))
    if num2>0:
       print(num1//num2)
    else:
        raise Exception('Tune Second number zero enter kiye hai')
except MYException as m:
    print(m)
except Exception as e:
    print(e)

