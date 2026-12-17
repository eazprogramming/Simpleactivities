import csv
from datetime import datetime
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

#datetime para kunin ang exact oras/petsa
#decimal: invalidop para di magpanic yung prog if mali ang format
#decimal: round_half_up para sa rounding decimal val
#pathlib: para sa paghahanap at pag open ng file
#pathlib need to para sa csv files

CENT = Decimal("0.01") #sukat ng price 
ZERO = Decimal("0.00") #zero ala pa benta

#gumawa ng pera function para sa pagcompute ng price
def pera(value):
    """iround ang val sa 2 dec"""
    return Decimal(str(value)).quantize(CENT, rounding=ROUND_HALF_UP) 
#quantize hanggang 2 dec lang kasi pera naman need e
# roundhalf para maround ang dulo ng decimal 


#gumawa ng function na to para pagcinompute walang kasamang comma and dot
def amount_from_text(text):
    #irereplace into blank para di magerror ang pagcompute
    cleaned_text = text.replace("₱", "").replace(",", "").strip()
    amount = Decimal(cleaned_text) #tapos ilalagay yung num dito

    if not amount.is_finite(): #if amount ay finite or NaN
        raise InvalidOperation #raise error if di valid 

    return pera(amount) #return ang  amount na pera

#peso sign to para ishow ang php sign
def peso(value):
    return f"₱{pera(value):,.2f}"  #ilalagay yung pera kasama yung sign tas value ng pera

#for quantity and price para di magerror ang input
def read_integer(prompt, minimum=0):
    while True:
        try:
            number = int(input(prompt))
        except ValueError:  #itong valueerror para pag error ang nilagay na value
            print("Please enter a whole number.") #ito lalabas
            continue

        if number < minimum: #para sure na positive num ang nilagay
            print(f"Please enter a number that is at least {minimum}.")
            continue

        return number

#dito for money
def read_money(prompt, minimum=ZERO): #yung ZERO yung kaninang ginawa na constantttt
    while True:
        try:
            amount = amount_from_text(input(prompt))
        except (InvalidOperation, ValueError):
            print("Please enter a valid amount, such as 15 or 15.50.")
            continue

        if amount < minimum:
            print(f"Please enter an amount of at least {peso(minimum)}.")
            continue

        return amount

#gagawa naman ng group sa product
class Product:
    def __init__(self, product_code, name, price, stock): #yung sel is mismong product
        self.product_code = product_code.strip().upper() #automatic capslock if may letter
        self.name = name.strip() 
        self.price = pera(price) #yung ginawa rin kanina function to
        self.stock = int(stock) #integer lang wala decimal

#yung cart mo so parag gumawa lang n object sa class nohhhhhh
class CartItem:
    def __init__(self, product, quantity): 
        self.product = product
        self.quantity = quantity
      
    @property #parang cashier
    def subtotal(self):
        return pera(self.product.price * self.quantity) #price ng product multiply sa quantity

#resibo gumawa lang para sa receiptttt
class Transaction:
    def __init__(self, transaction_id, items, discount_type, discount_rate):  #laman din ng resibo
        self.transaction_id = transaction_id
        self.created_at = datetime.now() #ito yung inimport sa unang code
        self.items = items
        self.discount_type = discount_type
        self.subtotal = pera(sum((item.subtotal for item in items), ZERO)) #total ng lahat ng item
        self.discount = pera(self.subtotal * discount_rate)
        self.total = pera(self.subtotal - self.discount) #yung total minus discount if meron
        self.payment = ZERO
        self.change = ZERO
#yung sariling pera ng customer
    def set_payment(self, payment):
        self.payment = pera(payment) #yung pera na binigay
        self.change = pera(self.payment - self.total) #yung binigay na pera minus sa total talaga


class POSSystem:
    def __init__(self, data_folder=None):
        # easy to find yung file.
        if data_folder is None:
            self.data_folder = Path(__file__).parent / "data" #automatic lng para di error
        else:
            self.data_folder = Path(data_folder) #if may data kang want dun na kukuha orsisib

        self.products_file = self.data_folder / "products.csv" #loc ng file para alam na productfile ay nasa csv 
        self.transactions_file = self.data_folder / "transactions.csv" #ganun din sa iba
        self.sales_items_file = self.data_folder / "sales_items.csv"

        self.make_data_files() 
        self.products = self.load_products()
 #make sure folder ay here so yk gawa nalang new pang gawa to ng folder
    def make_data_files(self):
        self.data_folder.mkdir(parents=True, exist_ok=True) #kita niyo bba yung mkdr gumagawa yan ng folder 
        #ito yung laman:
        file_headers = {
            self.products_file: ["product_code", "name", "price", "stock"],
            self.transactions_file: [
                "transaction_id",
                "created_at",
                "subtotal",
                "discount_type",
                "discount",
                "total",
                "payment",
                "change",
            ],
            self.sales_items_file: [
                "transaction_id",
                "created_at",
                "product_code",
                "product_name",
                "quantity",
                "unit_price",
                "amount",
            ],
        }
                    #bawat loc laman ng file ay nasa file header
        for file_path, headers in file_headers.items(): #kukunin yung parehong value at key parang dict
            if not file_path.exists(): 
                with open(file_path, "w", newline="", encoding="utf-8") as file: #newline: wala space, language para maintindihan ng computer
                    #if waley  open file tas write and ..
                    writer = csv.writer(file) #magwrite here ano yung file
                    writer.writerow(headers) #laman ng file parang papel

    def load_products(self):
        products = {} #parang kahon waley pa to
        #r ay for read 
        with open(self.products_file, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file) #babasahin yung csv
            #isaisahin bawat line
            for row in reader:
                #try yung product obj 
                try:
                    product = Product(
                        row["product_code"],
                        row["name"],
                        amount_from_text(row["price"]),
                        int(row["stock"]),
                    )
                   #if waley product code 
                    if not product.product_code or not product.name:
                        raise ValueError("product code and name cannot be blank") #ilagy na bawal blank pag value error 
                    if product.price <= ZERO or product.stock < 0:
                        raise ValueError("price must be positive and stock cannot be negative") #ganun lng din purpose ng value error
                    #if correct nama illgy sa product
                    products[product.product_code] = product
                except (KeyError, ValueError, InvalidOperation) as error:
                    print(f"Skipping an invalid product row: {error}")

        return products
       #pagsasave product
    def save_products(self):
        with open(self.products_file, "w", newline="", encoding="utf-8") as file: #so wrwite tayo ng sa file product
            field_names = ["product_code", "name", "price", "stock"] #yung lmn na kukunin
            writer = csv.DictWriter(file, fieldnames=field_names) #parang ballpen to ah
            writer.writeheader()

            #isaisahin isulat

            for product in self.products.values():
                writer.writerow( #dito sinulat each updated n may sinave bagong poduct
                    {
                        "product_code": product.product_code,
                        "name": product.name,
                        "price": str(product.price),
                        "stock": product.stock,
                    }
                )
#for finding prodct nmn
    def find_products(self, search_text):
        search_text = search_text.strip().lower() #automatic nkasmall letter yarn para mabasa

        return [
            product
            for product in self.products.values()
            if search_text in product.product_code.lower()
            or search_text in product.name.lower()
        ]
#para ishow lahat ng lst
    def show_products(self, products=None):
        if products is None:
            products = list(self.products.values())

        if not products: #if waley
            print("\nNo products found.")
            return

        print("\n" + "=" * 66)
        print(f"{'CODE':<12}{'PRODUCT':<28}{'PRICE':>13}{'STOCK':>13}") #spacing yung <
        print("-" * 66) 

        for product in products:
            print(
                f"{product.product_code:<12}"
                f"{product.name[:27]:<28}"
                f"{peso(product.price):>13}"
                f"{product.stock:>13}"
            )

        print("=" * 66)
#ito talaga una mkikita gagamit n ng if else condition
    def product_management_menu(self):
        #using loop para tuloy tuloy yng ask
        while True:
            print("\n--- Product Management ---")
            print("[1] Add product")
            print("[2] Edit product")
            print("[3] Delete product")
            print("[4] View products")
            print("[5] Search product")
            print("[6] Update stock")
            print("[7] Back to main menu")

            choice = input("Enter choice: ").strip()

            if choice == "1":
                self.add_product()
            elif choice == "2":
                self.edit_product()
            elif choice == "3":
                self.delete_product()
            elif choice == "4":
                self.show_products()
            elif choice == "5":
                self.search_product()
            elif choice == "6":
                self.update_stock()
            elif choice == "7":
                break
            else:
                print("Please choose a number 1 to 7 only.")

    def add_product(self):
        print("\n--- Add Product ---")
        product_code = input("Product code: ").strip().upper()

        if not product_code:
            print("Product code cannot be blank.")
            return
        if product_code in self.products:
            print("A product like that code already exists.")
            return

        name = input("Product name: ").strip()
        if not name:
            print("Product name cannot be blank.")
            return

        price = read_money("Price: ₱", minimum=Decimal("0.01"))
        stock = read_integer("Stock: ", minimum=0)
        self.products[product_code] = Product(product_code, name, price, stock)
        self.save_products()
        print("Product added.")

    def edit_product(self):
        product_code = input("\nEnter the product code to edit: ").strip().upper()
        product = self.products.get(product_code)

        if product is None:
            print("Product not found.")
            return

        new_name = input(f"Product name [{product.name}] (Enter to keep): ").strip()
        if new_name:
            product.name = new_name

        while True:
            new_price = input(f"Price [{peso(product.price)}] (Enter to keep): ").strip()
            if not new_price:
                break
            try:
                price = amount_from_text(new_price)
            except (InvalidOperation, ValueError):
                print("Please enter a valid price.")
                continue
            if price <= ZERO:
                print("Price should be greater than zero.")
                continue
            product.price = price #updated na yung price na edit ganun
            break

        self.save_products()
        print("Product updated.")
#pang delete
    def delete_product(self):
        product_code = input("\nEnter the product code to delete: ").strip().upper()
        product = self.products.get(product_code) 

        if product is None:
            print("Product not found.")
            return

        confirmation = input(f"Delete {product.name} ({product.product_code})? Enter y to confirm: ").strip().lower()

        if confirmation == "y":
            del self.products[product_code]
            self.save_products()
            print("Product deleted.")
        else:
            print("Delete cancelled.") #if indi "y" nilagay cancelled

 #search to
    def search_product(self): 
        search_text = input("\nSearch using a product code or name: ") 
        self.show_products(self.find_products(search_text))

    #update ng stock
    def update_stock(self):
        product_code = input("\nEnter the product code: ").strip().upper()
        product = self.products.get(product_code)

        if product is None:
            print("Product not found.")
            return

        print(f"Current stock for {product.name}: {product.stock}")
        product.stock = read_integer("Enter the new stock amount: ", minimum=0)
        self.save_products()
        print("Stock updated.")
#ung cart ipapakita laman
    def show_cart(self, items):
        print("\n--- Cart ---")
        print(f"{'CODE':<10}{'PRODUCT':<24}{'QTY':>6}{'PRICE':>13}{'AMOUNT':>13}")
        print("-" * 66)
#dito isaisahin lalabas gamit foorloop
        for item in items:
            print(
                f"{item.product.product_code:<10}" #yun prod code
                f"{item.product.name[:23]:<24}" #name
                f"{item.quantity:>6}" #ilan nbili
                f"{peso(item.product.price):>13}" #yung price
                f"{peso(item.subtotal):>13}" #yung total ng price and dami
            )

        subtotal = sum((item.subtotal for item in items), ZERO)  #naota n to knina
        print("-" * 66)
        print(f"{'Subtotal:':>52} {peso(subtotal):>13}")

#ito if may discount
    def choose_discount(self):
        discount_options = {
            "1": ("No Discount", Decimal("0.00")),
            "2": ("Senior Citizen - 20%", Decimal("0.20")),#so base a requiremnts need 20% pag senior
            "3": ("Student - 10%", Decimal("0.10")), #sa student sabi 10%
        }

        while True:
            print("\nDiscount:")
            print("[1] No Discount")
            print("[2] Senior Citizen - 20%")
            print("[3] Student - 10%")
            choice = input("Enter choice: ").strip() #pipili ung user here if student ba siya or matanda na

            if choice in discount_options: 
                return discount_options[choice]

            print("Please choose 1, 2, or 3.")

#para dipareparehas receipt
    def next_transaction_id(self):
        highest_id = 0

        #ipapakita current receipt
        with open(self.transactions_file, "r", newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                try:
                    highest_id = max(highest_id, int(row["transaction_id"]))
                except (KeyError, ValueError):
                    continue

        return f"{highest_id + 1:05d}"

    def new_transaction(self):
        print("\n--- New Transaction ---")
        items = [] #listna bibilhin

        while True:
            product_code = input( "Enter product code (press Enter when finished): " ).strip().upper()

            if not product_code:
                break

            product = self.products.get(product_code)
            if product is None:
                print("Product not found.")
                continue

            print(f"Product: {product.name}")
            print(f"Price: {peso(product.price)}")
            quantity = read_integer("Enter quantity: ", minimum=1) #ilam bibilhin

            cart_item = next(
                (item for item in items if item.product.product_code == product_code),
                None,
            )
            quantity_in_cart = cart_item.quantity if cart_item else 0

            if quantity + quantity_in_cart > product.stock:
                print(f"Not enough stock. Available stock: {product.stock}.")
                continue

            if cart_item:
                cart_item.quantity += quantity
            else:
                items.append(CartItem(product, quantity))

            print(f"Item subtotal: {peso(product.price * quantity)}")
            self.show_cart(items)

        if not items:
            print("Transaction cancelled because the cart is empty.")
            return

        discount_type, discount_rate = self.choose_discount()
        transaction = Transaction(
            self.next_transaction_id(), items, discount_type, discount_rate
        )

        print(f"\nSubtotal: {peso(transaction.subtotal)}")
        print(f"Discount ({discount_type}): {peso(transaction.discount)}")
        print(f"Total: {peso(transaction.total)}")

        payment = read_money("Enter payment: ₱", minimum=ZERO)
        while payment < transaction.total:
            print("Insufficient payment!")
            print(f"Please enter an amount equal to or greater than {peso(transaction.total)}.")
            payment = read_money("Enter payment: ₱", minimum=ZERO)

        transaction.set_payment(payment)

        # Stock only changes after the customer has paid enough.
        for item in transaction.items:
            item.product.stock -= item.quantity

        self.save_products()
        self.save_transaction(transaction)
        self.print_receipt(transaction)

    def save_transaction(self, transaction):
        created_at = transaction.created_at.isoformat(timespec="seconds")

        with open(
            self.transactions_file, "a", newline="", encoding="utf-8"
        ) as file:
            writer = csv.DictWriter(
                file,
                fieldnames=[
                    "transaction_id",
                    "created_at",
                    "subtotal",
                    "discount_type",
                    "discount",
                    "total",
                    "payment",
                    "change",
                ],
            )
            writer.writerow(
                {
                    "transaction_id": transaction.transaction_id,
                    "created_at": created_at,
                    "subtotal": str(transaction.subtotal),
                    "discount_type": transaction.discount_type,
                    "discount": str(transaction.discount),
                    "total": str(transaction.total),
                    "payment": str(transaction.payment),
                    "change": str(transaction.change),
                }
            )

        with open(self.sales_items_file, "a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=[
                    "transaction_id",
                    "created_at",
                    "product_code",
                    "product_name",
                    "quantity",
                    "unit_price",
                    "amount",
                ],
            )
            for item in transaction.items:
                writer.writerow(
                    {
                        "transaction_id": transaction.transaction_id,
                        "created_at": created_at,
                        "product_code": item.product.product_code,
                        "product_name": item.product.name,
                        "quantity": item.quantity,
                        "unit_price": str(item.product.price),
                        "amount": str(item.subtotal),
                    }
                )

    def print_receipt(self, transaction):
        print("\n" + "=" * 64)
        print("METRO BUSINESS COLLEGE".center(64))
        print("POINT-OF-SALE".center(64))
        print("=" * 64)
        print(f"Transaction No.: {transaction.transaction_id}")
        print(f"Date: {transaction.created_at.strftime('%m/%d/%Y %I:%M %p')}")
        print()
        print(f"{'Product':<24}{'Qty':>6}{'Price':>16}{'Amount':>16}")
        print("-" * 64)

        for item in transaction.items:
            print(
                f"{item.product.name[:23]:<24}"
                f"{item.quantity:>6}"
                f"{peso(item.product.price):>16}"
                f"{peso(item.subtotal):>16}"
            )

        print("-" * 64)
        print(f"{'Subtotal:':>47} {peso(transaction.subtotal):>16}")
        print(f"{'Discount:':>47} {peso(transaction.discount):>16}")
        print(f"{'TOTAL:':>47} {peso(transaction.total):>16}")
        print()
        print(f"{'Cash:':>47} {peso(transaction.payment):>16}")
        print(f"{'Change:':>47} {peso(transaction.change):>16}")
        print("=" * 64)
        print("THANK YOU!".center(64))
        print("=" * 64)

    def sales_report(self):
        with open(self.transactions_file, "r", newline="", encoding="utf-8") as file:
            transactions = list(csv.DictReader(file))

        with open(self.sales_items_file, "r", newline="", encoding="utf-8") as file:
            sold_items = list(csv.DictReader(file))

        total_transactions = len(transactions)
        total_items_sold = sum(int(item["quantity"]) for item in sold_items)
        gross_sales = sum(
            (pera(transaction["subtotal"]) for transaction in transactions), ZERO
        )
        total_discounts = sum(
            (pera(transaction["discount"]) for transaction in transactions), ZERO
        )
        net_sales = sum(
            (pera(transaction["total"]) for transaction in transactions), ZERO
        )

        today = datetime.now().date().isoformat()
        sales_today = sum(
            (
                pera(transaction["total"])
                for transaction in transactions
                if transaction["created_at"].startswith(today)
            ),
            ZERO,
        )

        product_sales = {}
        for item in sold_items:
            product_code = item["product_code"]
            if product_code not in product_sales:
                product_sales[product_code] = {
                    "name": item["product_name"],
                    "quantity": 0,
                }
            product_sales[product_code]["quantity"] += int(item["quantity"])

        print("\n" + "=" * 42)
        print("SALES REPORT".center(42))
        print("=" * 42)
        print(f"Total Transactions: {total_transactions}")
        print(f"Total Items Sold:   {total_items_sold}")
        print(f"Gross Sales:        {peso(gross_sales)}")
        print(f"Total Discounts:    {peso(total_discounts)}")
        print(f"Net Sales:          {peso(net_sales)}")
        print(f"Sales Today:        {peso(sales_today)}")

        if product_sales:
            most_sold_code = max(
                product_sales, key=lambda code: product_sales[code]["quantity"]
            )
            most_sold_product = product_sales[most_sold_code]
            print(
                "Most Sold Product:  "
                f"{most_sold_product['name']} "
                f"({most_sold_product['quantity']} sold)"
            )
        else:
            print("Most Sold Product:  No sales yet")

        print("=" * 42)

    def run(self):
        while True:
            print("\n=================================")
            print("       POINT-OF-SALE SYSTEM")
            print("=================================")
            print("[1] Product Management")
            print("[2] New Transaction")
            print("[3] View Products")
            print("[4] Search Product")
            print("[5] Sales Report")
            print("[6] Exit")

            choice = input("Enter choice: ").strip()

            if choice == "1":
                self.product_management_menu()
            elif choice == "2":
                self.new_transaction()
            elif choice == "3":
                self.show_products()
            elif choice == "4":
                self.search_product()
            elif choice == "5":
                self.sales_report()
            elif choice == "6":
                print("Goodbye!")
                break
            else:
                print("Please choose a number from 1 to 6.")


def main():
    pos_system = POSSystem()
    pos_system.run()


if __name__ == "__main__":
    main()
