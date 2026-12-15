# Skincare Inventory System

A menu-driven Python program for managing a wholesale skincare product inventory. It lets you view stock, sell products to customers, and restock from suppliers, with invoices generated automatically for every transaction.

## Features

- **Display products**: formatted table with name, brand, stock, unit price, pack price and units per pack
- **Sell products**: sell by single unit or by pack; a **5% discount** applies when buying 2 or more packs
- **Purchase products**: restock from a supplier and update stock levels
- **Invoices**: a text invoice is generated for every sale and purchase
- **Persistent storage**: inventory is saved to `inventory.txt` after every transaction

## Project structure

```
.
├── main.py          # Menu, reading/writing inventory, display
├── sell.py          # Selling logic, discounts, sales invoices
├── purchase.py      # Restocking logic, purchase invoices
└── inventory.txt    # Product data
```

## Requirements

- Python 3.x (no external libraries)

## How to run

```bash
python main.py
```

Run it from the project folder so it can find `inventory.txt`.

## Usage

```
=========== SKINCARE INVENTORY SYSTEM ===========
1. Display Products
2. Sell Product
3. Purchase Product
4. Exit
```

**Selling:** enter the customer name and product name, choose *Unit* or *Pack*, then enter the quantity. Stock is stored in units, so selling a pack deducts the pack size from stock. Invoice is saved as `<customer>_sale_invoice.txt`.

**Purchasing:** enter the supplier name, product name and quantity (in units). Invoice is saved as `<supplier>_purchase_invoice.txt`.

## Inventory file format

Each line in `inventory.txt` is:

```
Product Name, Brand, Stock (units), Unit Price, Pack Price, Units per Pack
```

Example:

```
Vitamin C Serum 30ml, GlowLab, 900, 120, 1100, 10
```

A pack price of `0` means the product is not sold in packs (shown as `N/A`).

## Known limitations

- No validation for negative or non-numeric quantities
- Invoices are named after the customer/supplier, so a repeat name overwrites the earlier invoice
- One product per transaction

## Possible improvements

- Input validation and error handling
- Unique invoice filenames (e.g. with a timestamp)
- Multi-item bills
- Low-stock alerts
