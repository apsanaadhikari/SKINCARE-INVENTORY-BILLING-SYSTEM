from datetime import datetime


# Generate sales invoice
def generate_sell_invoice(customer_name, product_name, quantity, total):

    file_name = customer_name + "_sale_invoice.txt"

    file = open(file_name, "w")

    file.write("=========== SALES INVOICE ===========\n")
    file.write("Customer Name: " + customer_name + "\n")
    file.write("Product Name: " + product_name + "\n")
    file.write("Quantity: " + str(quantity) + "\n")
    file.write("Total Amount: Rs " + str(total) + "\n")
    file.write("Date: " + str(datetime.now()) + "\n")

    file.close()


# Sell product
def sell_product(product_list):

    print("\n=========== SELL PRODUCT ===========")

    customer_name = input("Enter customer name: ")
    product_name = input("Enter product name: ")

    selected = None

    for item in product_list:

        if item[0].lower() == product_name.lower():
            selected = item
            break

    if selected == None:
        print("Product not found!")
        return

    print("\n1. Unit")
    print("2. Pack")

    choice = input("Enter choice: ")

    quantity = int(input("Enter quantity: "))

    total = 0

    # Unit selling
    if choice == "1":

        if quantity > selected[2]:
            print("Not enough stock!")
            return

        total = quantity * selected[3]

        selected[2] = selected[2] - quantity

    # Pack selling
    elif choice == "2":

        units_needed = quantity * selected[5]

        if units_needed > selected[2]:
            print("Not enough stock!")
            return

        total = quantity * selected[4]

        # Discount
        if quantity >= 2:
            discount = total * 0.05
            total = total - discount

        selected[2] = selected[2] - units_needed

    else:
        print("Invalid choice!")
        return

    print("\n=========== BILL ===========")
    print("Customer Name:", customer_name)
    print("Product Name:", selected[0])
    print("Total Amount: Rs", total)

    generate_sell_invoice(customer_name, selected[0], quantity, total)

    print("Invoice generated successfully!")
