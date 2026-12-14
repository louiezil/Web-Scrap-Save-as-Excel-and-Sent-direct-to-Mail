from bs4 import BeautifulSoup
from scrap import scrapping
import logging


def beauty():
    try:
        data = scrapping()
        dic = {}
        soup = BeautifulSoup(data, "html.parser")
        products = soup.find_all(attrs={"data-testid": "product"})
        for e_p in products:
            model = e_p.find(
                attrs={"weight": "medium", "fs": "500"}, class_="productTitle"
            )
            info = e_p.find(
                attrs={"weight": "normal", "fs": "500"}, class_="productInfoLine"
            )
            price = e_p.find(
                attrs={"data-testid": "display-price", "testid": "display-price"},
                class_="productPrice",
            )

            discounted_price = e_p.find(attrs={"data-testid": "crossed-price"})
            discounted_price_percentage = e_p.find(class_="percentPromotionReduction")

            if discounted_price:
                discounted_price_percentage = e_p.find(
                    class_="percentPromotionReduction"
                )
                if discounted_price_percentage:
                    dpp = discounted_price_percentage.text
                    dp = discounted_price.text
            else:
                dpp = 0
                dp = 0
            dic[model.text] = {
                "info": info.text,
                "price": price.text,
                "discounted_price": dp,
                "discounted_price_percentage": dpp,
            }
        return dic
    except Exception:
        logging.exception("error with beauty")
        return None


if __name__ == "__main__":
    beauty()
