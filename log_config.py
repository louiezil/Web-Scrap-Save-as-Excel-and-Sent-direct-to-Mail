import logging


def logs():
    logging.basicConfig(
        filename="scrap.log",
        level=logging.INFO,
        format="%(asctime)s -%(levelname)s -%(message)s ",
    )
