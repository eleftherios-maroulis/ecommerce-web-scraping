from . import offline_http
from lxml import html
from urllib.parse import urljoin
from threading import *
from time import sleep

ebay_product = []


class Ebay(Thread):
    def run(self):
        resp = offline_http.get(url="https://www.ebay.com/sch/i.html?_nkw=top+selling+items&_sop=12", headers={
          "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/85.0.4183.83 Safari/537.36"
        })

        tree = html.fromstring(html=resp.content)
        products = tree.xpath('//li[@class="s-item    "]/div/div[contains(@class, "s-item__info clearfix")]/a/@href')[0]
        absl = urljoin(base="https://www.ebay.com/sch/i.html?_nkw=top+selling+items&_sop=12", url=products)

        resp2 = offline_http.get(url=absl, headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                          "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/85.0.4183.83 Safari/537.36"
        })

        tree2 = html.fromstring(html=resp2.content)
        teliko_product = tree2.xpath('.//h1/text()')[0]
        # print(teliko_product)
        ebay_product.append(teliko_product)
        sleep(1)

