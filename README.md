# Intelligent Retail Inventory, Billing & Sales Analytics System

A console-based Python application for managing retail inventory, recording sales,
generating customer bills, viewing stock information, and maintaining compressed
sales backups.

## Features

- Add standard, physical, and digital products
- Store and automatically load inventory records
- Sell products and update stock levels
- Generate a sale receipt with quantity, unit price, and total
- View all products and product names
- Identify low-stock products
- Check overall stock availability
- Calculate total sales revenue
- View the five most recent sales
- Create a gzip backup of sales records

## Product Types

| Type | Pricing behavior |
|---|---|
| Standard | Product price multiplied by quantity |
| Physical | Product price plus a ₹20 packaging charge per unit |
| Digital | Product price with a 10% discount |

## Project Structure

```text
retail_management_system/
├── main.py          # Console menu and application entry point
├── models.py        # Product classes and data reconstruction
├── services.py      # Inventory operations and sales analytics
├── storage.py       # JSON, JSONL, and gzip file storage
├── exceptions.py    # Application-specific exceptions
├── data/
│   ├── products.json
│   └── sales.jsonl
└── backups/
    └── sales_backup.jsonl.gz
```

## Requirements

- Python 3.8 or newer
- No external packages required

## Installation

1. Clone or download this repository.
2. Open a terminal in the project directory.
3. Run the application with:

```powershell
cd retail_management_system
python main.py
```

## Usage

The application starts with an interactive menu:

```text
1. Add Standard Product
2. Add Physical Product
3. Add Digital Product
4. View Products
5. Sell Product
6. View Low Stock Products
7. View Product Names
8. View Stock Status
9. View Total Sales Revenue
10. View Recent Sales
11. Compress Sales Records
0. Exit
```

Enter a menu number and follow the prompts. Product IDs must be unique, and
product prices must be greater than zero. Stock quantities cannot be negative.

## Data Storage

The application stores data relative to the `retail_management_system` directory:

- `data/products.json` contains saved inventory as JSON.
- `data/sales.jsonl` contains one JSON sale record per line.
- `backups/sales_backup.jsonl.gz` is created when option `11` is selected.

The storage module creates missing data directories and files automatically.
The low-stock threshold is 5 units.

## Example

To add and sell a standard product:

1. Select `1` to add a standard product.
2. Enter a unique Product ID, name, price, and starting stock.
3. Select `5` to sell the product.
4. Enter the Product ID and quantity.

The sale is appended to `data/sales.jsonl`, and the updated stock is saved to
`data/products.json`.

## Error Handling

The application reports invalid menu choices and input values, duplicate or
missing products, insufficient stock, and malformed or inaccessible data. It
continues running after recoverable errors instead of exiting.
