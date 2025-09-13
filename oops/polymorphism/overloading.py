# class shoping:
#     def add_to_cart(self, item, quantity =1, price=None):
#         if item and not price:
#             print(f"Added {item} * {quantity} to the cart  ( price not provided )")
#         elif item and price:
#             print(f"Added {item} * {quantity} at price  Rs.{price} to the cart  ")
# object1= shoping()
# object1.add_to_cart("book", 2 , 10)
# object1.add_to_cart("pen")
# object1.add_to_cart("pencil", 5)




#using functional arguments
class shoping:
    def add_to_cart(self, *args):
        if len(args)==0:
            print("item not provided")
        elif len(args)==1:
            print(f"Added {args[0]} * {1} to the cart  ( price not provided )")
        elif len(args)==2:
            print(f"Added {args[0]} * {args[1]} to the cart  ( price not provided )")
        else:
            print(f"Added {args[0]} * {args[1]}and price {args[2]} to the cart  ( price not provided )")

object1= shoping()
object1.add_to_cart("book", 2 , 10)
object1.add_to_cart("pen")
object1.add_to_cart("pencil", 5)
object1.add_to_cart()