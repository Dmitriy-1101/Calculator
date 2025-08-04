def summ(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b==0:
        print('На ноль делить нельзя')
    else:
        return a / b
def pov(a,b):
    return a**b
def main():
    while input('Для продолжения нажмите enter, для выхода q')!= 'q':
        a=int(input('Введите первое число '))
        b=int(input('Введите второе число '))
        c=input('Введите знак операции ')
    if c=='+':
        summ(a,b)
    elif c=='-':
        sub(a,b)
    elif c=='*':
        mul(a,b)
    elif c=='/':
        div(a,b)
    elif c=='**':
        pov(a,b)
    else:
        print('Попробуйте еще раз')

main()







