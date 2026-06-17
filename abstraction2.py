from abc import ABC, abstractmethod
class payment():
    @abstractmethod
    def pay(self):
        pass
class upi():
    def pay(self):
        print("payment with upi")
class creditcard():
    def pay(self):
        print("payment with creditcard")
p1=creditcard()
p1.pay()
p2=upi()
p2.pay()