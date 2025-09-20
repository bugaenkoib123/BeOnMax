from itertools import count


class Pizza():
    count = 0
    def __init__(self,x1,x2):
        print(x1+x2)
        Pizza.count += 1
        print(Pizza.count)




re1=Pizza(10,10)
re2=Pizza(25,45)
