class rectangle:
    def __init__(self,width,length):
        self.width = width
        self.length = length
    def get_area(self):
         return self.width*self.length
my_box = rectangle(10,5)
area = my_box.get_area()
print(f"The area of the rectangle is : {area}")