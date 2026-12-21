from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    
    @abstractmethod
    def pay(self, amount):
        pass

class CardPayment(PaymentMethod):
    def pay(self, amount):
        print(f"Paid ₹{amount} using Card")
        
card1 = CardPayment()
card1.pay(500)