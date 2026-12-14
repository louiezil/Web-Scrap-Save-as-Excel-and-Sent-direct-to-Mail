from openpyxl import Workbook
import logging
from bs_soup import beauty
from datetime import datetime
from mimetypes import guess_type
from pathlib import Path


def sheeting():
    try:
        dic = beauty()
        wb = Workbook()
        ws = wb.active
        date = datetime.now().strftime("%d_%m_%Y__ %H_%M_%S")
        file_name = f"{date}.xlsx"
        if not dic:
            logging.warning("No data In dictionary")
            return None, None
        ws.append(
            [
                "Brand",
                "info",
                "price",
                "discounted_price",
                "discounted_price_percentage",
            ]
        )
        for model, details in dic.items():
            ws.append(
                [
                    model,
                    details.get("info"),
                    details.get("price"),
                    details.get("discounted_price"),
                    details.get("discounted_price_percentage"),
                ]
            )
            ws.append(["================"])
        cate, sub_cate = guess_type(f"{file_name}.xlsx")[0].split("/")
        folder = Path.cwd() / cate
        folder.mkdir(exist_ok=True)
        wb.save(f"{folder}/{file_name}")
        return folder, file_name
    except Exception:
        logging.exception("error with excel")
        return None, None


if __name__ == "__main__":
    sheeting()
