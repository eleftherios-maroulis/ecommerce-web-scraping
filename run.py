# from app import Amazon
from spiders import app, ebay


def run():
    amazon = app.Amazon()
    ebay2 = ebay.Ebay()
    amazon.start()
    ebay2.start()
    amazon.join()
    ebay2.join()








