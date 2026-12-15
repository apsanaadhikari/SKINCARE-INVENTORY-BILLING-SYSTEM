from datetime import datetime


# Generate purchase invoice
def generate_purchase_invoice(supplier_name, product_name, quantity, total):

    file_name = supplier_name + "_purchase_invoice.txt"

    file = open(file_name, "w")

    file.write("=========== PURCHASE INVOICE ===========\n")
    file.write("Supplier Name: " + supplier_name + "\n")
    file.write("Product Name: " + product_name + "\n")
    file.write("Quantity: " + str(quantity) + "\n")
    file.write("Total Cost: Rs " + str(total) + "\n")
    file.write("Date: " + str(datetime.now()) + "\n")

    file.close()


# Purchase product
def purchase_product(product_list):

    print("\n=========== PURCHASE PRODUCT ===========")

    supplier_name = input("Enter supplier name: ")
    product_name = input("Enter product name: ")

    selected = None

    for item in product_list:

        if item[0].lower() == product_name.lower():
            selected = item
            break

    if selected == None:
        print("Product not found!")
        return

    quantity = int(input("Enter quantity: "))

    total = quantity * selected[3]

    selected[2] = selected[2] + quantity

    print("\n=========== PURCHASE DETAILS ===========")
    print("Supplier Name:", supplier_name)
    print("Product Name:", selected[0])
    print("Quantity:", quantity)
    print("Total Cost: Rs", total)

    generate_purchase_invoice(supplier_name, selected[0], quantity, total)

    print("Purchase invoice generated successfully!")
