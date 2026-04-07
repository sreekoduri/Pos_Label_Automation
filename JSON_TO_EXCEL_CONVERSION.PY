import json
import pandas as pd


def extract_rows_from_json(data):
    rows = []

    for product in data:
        product_name = product.get("name", "")
        category_name = product.get("category", "")

        for detail in product.get("details", []):
            brand_name = detail.get("brand", "")

            for fin in detail.get("financials", []):
                barcodes = fin.get("barcode", [])
                barcode_value = ", ".join(str(b) for b in barcodes) if isinstance(barcodes, list) else str(barcodes)

                row = {
                    "Productname": product_name,
                    "CategoryName": category_name,
                    "BrandName": brand_name,
                    "quantity": fin.get("quantity", ""),
                    "Units": fin.get("units", ""),
                    "packcount": "",        # leave blank for user to fill later
                    "label_for": "",        # leave blank for user to fill later
                    "barcode": barcode_value,
                    "price": fin.get("price", ""),
                    "dprice": fin.get("dprice", ""),
                    "countInStock": fin.get("countInStock", "")
                }
                rows.append(row)

    return rows


def json_to_excel(json_file_path, excel_file_path):
    with open(json_file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    rows = extract_rows_from_json(data)
    df = pd.DataFrame(rows)

    # Optional: sort nicely
    df = df.sort_values(
        by=["CategoryName", "Productname", "BrandName", "quantity", "Units"],
        ascending=[True, True, True, True, True]
    )

    df.to_excel(excel_file_path, index=False)
    print(f"Excel file created successfully: {excel_file_path}")


if __name__ == "__main__":
    json_file_path = "ManaKiranaDB_06_04_26.products.json"   # change this to your JSON file name
    excel_file_path = "labels_output.xlsx"  # output Excel file name
    json_to_excel(json_file_path, excel_file_path)