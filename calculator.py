class calculator:
    def add(self,a,b):
        print(f'The sum of {a} and {b} is {a+b}')
    def sub(self,a,b):
        print(f'The difference of {a} and {b} is {a-b}')
    def mul(self,a,b):
        print(f'The product of {a} and {b} is {a*b}')
    def div(self,a,b):
        if b != 0:
            print(f'The division of {a} by {b} is {a/b:.2f}')
        else:
            print('Error: Division by zero is not allowed.')
c=calculator()
c.add(10,5)
c.sub(10,5)
c.mul(10,6)
c.div(10,6)