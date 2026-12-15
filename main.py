from sell import sell_product
from purchase import purchase_product


# Read inventory file
def read_inventory():

    file = open("inventory.txt", "r")
    data = file.readlines()
    file.close()

    product_list = []

    for line in data:

        parts = line.split(",")

        product = [
            parts[0],
            parts[1][1:],
            int(parts[2]),
            int(parts[3]),
            int(parts[4]),
            int(parts[5])
        ]

        product_list.append(product)

    return product_list


# Rewrite inventory file
def write_inventory(product_list):

    file = open("inventory.txt", "w")

    for item in product_list:

        line = (
            item[0] + ", " +
            item[1] + ", " +
            str(item[2]) + ", " +
            str(item[3]) + ", " +
            str(item[4]) + ", " +
            str(item[5]) + "\n"
        )

        file.write(line)

    file.close()


# Display products
def display_products(product_list):

    print("\n================ AVAILABLE SKINCARE PRODUCTS ================\n")

    print("{:<25} {:<20} {:<10} {:<15} {:<15} {:<15}".format(
        "Product Name",
        "Brand",
        "Stock",
        "Unit Price",
        "Pack Price",
        "Per Pack"
    ))

    print("-" * 110)

    for item in product_list:

        if item[4] == 0:
            pack_price = "N/A"
        else:
            pack_price = item[4]

        print("{:<25} {:<20} {:<10} {:<15} {:<15} {:<15}".format(
            item[0],
            item[1],
            item[2],
            item[3],
            pack_price,
            item[5]
        ))


# Main system
def main():

    products = read_inventory()

    while True:

        print("\n=========== SKINCARE INVENTORY SYSTEM ===========")
        print("1. Display Products")
        print("2. Sell Product")
        print("3. Purchase Product")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            display_products(products)

        elif choice == "2":
            sell_product(products)
            write_inventory(products)

        elif choice == "3":
            purchase_product(products)
            write_inventory(products)

        elif choice == "4":
            print("Thank you for using the Skincare Inventory System!")
            break

        else:
            print("Invalid choice!")


main()
