import json
import gzip
import os


class StorageManager:

    def __init__(self):
        self.data_dir = "data"
        self.backup_dir = "backups"

        os.makedirs(self.data_dir, exist_ok=True)
        os.makedirs(self.backup_dir, exist_ok=True)

        self.products_file = os.path.join(
            self.data_dir, "products.json"
        )

        self.sales_file = os.path.join(
            self.data_dir, "sales.jsonl"
        )

        if not os.path.exists(self.products_file):
            self.save_products([])

        if not os.path.exists(self.sales_file):
            with open(self.sales_file, "w", encoding="utf-8"):
                pass

    def save_products(self, products):
        """Write all products into a JSON file."""

        with open(
            self.products_file, "w", encoding="utf-8"
        ) as file:
            json.dump(products, file, indent=4)

    def load_products(self):
        """Read product records from JSON."""

        try:
            with open(
                self.products_file, "r", encoding="utf-8"
            ) as file:
                return json.load(file)

        except FileNotFoundError:
            return []

        except json.JSONDecodeError:
            print("Warning: Product file contains invalid JSON.")
            return []

    def append_sale(self, sale):
        """Append one sale record using JSON Lines format."""

        with open(
            self.sales_file, "a", encoding="utf-8"
        ) as file:
            file.write(json.dumps(sale) + "\n")

    def sales_generator(self):
        """Read sales records one at a time."""

        with open(
            self.sales_file, "r", encoding="utf-8"
        ) as file:

            for line in file:
                if not line.strip():
                    continue

                try:
                    yield json.loads(line)

                except json.JSONDecodeError:
                    print("Skipping an invalid sales record.")

    def compress_sales(self):
        """Compress sales records using gzip."""

        backup_file = os.path.join(
            self.backup_dir, "sales_backup.jsonl.gz"
        )

        with open(self.sales_file, "rb") as source:
            with gzip.open(backup_file, "wb") as target:
                while True:
                    chunk = source.read(1024 * 1024)

                    if not chunk:
                        break

                    target.write(chunk)

        return backup_file