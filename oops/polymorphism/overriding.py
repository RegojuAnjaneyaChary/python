class payment:
    def makepyment(self):
        print("payment in process")
class CCpayment(payment):
    def makepyment(self, amount):
        #super().makepyment()
        print(f"{amount} paid through CC")

class UPIpayment(payment):
    def makepyment(self, amount):
        print(f"{amount} paid through UPI")
class apppayment(payment):
    def makepyment(self, amount):
        print(f"{amount} paid through app")
c1= CCpayment()
c1.makepyment(3000)