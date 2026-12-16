##The Adapter pattern (also called Wrapper) lets two classes with incompatible interfaces
#  work together without changing their existing code

class legacyCardTerminal:
    def changeCents(self,cents:int) ->str:
        return f"charged {cents} cents via legacy Terminal"



class cardTerminalAdapter:
    def __init__(self,terminal:legacyCardTerminal):
        self.terminal = terminal


    def pay(self,euros:float) -> str:
        cents = (euros * 100)    
        return self.terminal.changeCents(cents)


def check_out(paymet_gateway,amount_euros:float) -> None:
    print(paymet_gateway.pay(amount_euros))    


legacy = legacyCardTerminal()
adapter = cardTerminalAdapter(legacy)


check_out(adapter,19.9)

    