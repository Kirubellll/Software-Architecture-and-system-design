from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount: float) -> str:
        """Every payment method must implement pay()."""
        pass


class CardPayment(PaymentMethod):
    def pay(self, amount: float) -> str:
        return f"Paid €{amount:.2f} by card"


class CashPayment(PaymentMethod):
    def pay(self, amount: float) -> str:
        return f"Paid €{amount:.2f} in cash"


# PaymentMethod(10) -> Raises TypeError: Can't instantiate abstract class

for method in (CardPayment(), CashPayment()):
    print(method.pay(25))
