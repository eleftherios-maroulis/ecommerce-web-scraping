from . import offline_http
from lxml import html
from urllib.parse import urljoin
from threading import *
from time import sleep

A_product = []


class Amazon(Thread):

    payload = {}

    def run(self):

        resp = offline_http.get(url="https://www.amazon.com/Best-Sellers/zgbs", headers={
          "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/85.0.4183.83 Safari/537.36"
        })
        tree = html.fromstring(html=resp.content)
        toy_link = tree.xpath('//div[@class="zg_homeWidget"]/div/a/@href')[0]
        toy_absl = urljoin(base="https://www.amazon.com/Best-Sellers/zgbs", url=toy_link)
        # print(toy_absl)  # Check

        toy_resp = offline_http.get(url=toy_absl, headers={
          "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/85.0.4183.83 Safari/537.36",
          })

        toy_tree = html.fromstring(html=toy_resp.content)
        detail_toy_link = toy_tree.xpath('//li[@class="zg-item-immersion"]/span/div/span/a[@class="a-link-normal"]/@href')[0]
        detail_teliko_absl = (urljoin(base="https://www.amazon.com", url=detail_toy_link))

        detail_teliko_toy_resp = offline_http.get(url=detail_teliko_absl, headers={
          "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, "
                        "like Gecko) Chrome/85.0.4183.83 Safari/537.36",
        })
        detail_teliko_toy_tree = html.fromstring(html=detail_teliko_toy_resp.content)
        amazon = detail_teliko_toy_tree.xpath('//span[@id="productTitle"]/text()')[0].strip()
        # print(amazon)
        A_product.append(amazon)
        sleep(1)













