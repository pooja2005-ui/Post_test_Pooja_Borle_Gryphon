from abc import ABC,abstractmethod

class Payload(ABC):
    @abstractmethod
    def pay(self):
        pass
    @abstractmethod
    def receipt(self):
        pass


class Gpay(Payload):
    def pay(self):
        print("You are paying through Gpay...")

    def receipt(self):
        print("Receipt is ready of Gpay...")

class Creditcard(Payload):
    def pay(self):
        print("you  are paying through credit card ..")

    def receipt(self):
        print("Receipt is ready for credit card..")

g = Gpay()
c = Creditcard()

g.pay()
g.receipt()

c.pay()
c.receipt()