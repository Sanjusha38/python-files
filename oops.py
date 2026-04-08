class Flipcart:
    discount = 10
    
    @classmethod
    def updateDiscount(cls,new_discount):
        cls.discount = new_discount
        
    @staticmethod
    def welcome():
        print('welcome to the flipcart')

    def myorders(self,order_id):
        self.order_id=order_id
        print(f"you have order these product with id:{self.order_id}")
        
anju =  Flipcart()
himaja = Flipcart()

print(anju.discount)
print(Flipcart.discount)

anju.myorders(1)

print(anju.order_id)
anju.myorders(1)

print(anju.order_id)

anju.updateDiscount(20)
anju.myorders(2)
anju.welcome()

Flipcart.updateDiscount(20)
Flipcart.welcome()
    
