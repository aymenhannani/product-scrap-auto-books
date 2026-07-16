import scrapy
from scrapy.exceptions import CloseSpider
from scrapy.linkextractors import LinkExtractor
from scrapy.spiders import CrawlSpider, Rule


class BooksSpider(CrawlSpider):
    name = "books"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["https://books.toscrape.com/catalogue/page-1.html"]

    custom_settings = {
        "FEED_URI": "products.csv",
        "FEED_FORMAT": "csv",
        "FEED_EXPORT_FIELDS": ["title", "price", "rating", "availability", "category", "product_url"],
        "FEED_OVERWRITE": True,
        "FEED_EXPORT_ENCODING": "utf-8",
        "CLOSESPIDER_ITEMCOUNT": 1000,
        "ROBOTSTXT_OBEY": False,
        "DOWNLOAD_DELAY": 0.1,
        "CONCURRENT_REQUESTS": 8,
        "COOKIES_ENABLED": False,
    }

    rules = (
        Rule(LinkExtractor(allow=r"/catalogue/page-\d+\.html$"), follow=True),
        Rule(LinkExtractor(allow=r"/catalogue/.+/index\.html$"), callback="parse_item", follow=False),
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.items_scraped = 0

    def parse_item(self, response):
        if self.items_scraped >= 1000:
            raise CloseSpider("Reached 1000-item limit")

        title = response.css("h1::text").get(default="").strip()
        price = response.css(".price_color::text").get(default="").strip()
        rating = response.css(".star-rating::attr(class)").get(default="")
        availability = response.css(".availability::text").getall()
        availability = " ".join(part.strip() for part in availability if part.strip())
        category = response.css(".breadcrumb li:nth-child(3) a::text").get(default="").strip()
        product_url = response.url

        rating_value = ""
        if rating:
            rating_map = {
                "One": "1",
                "Two": "2",
                "Three": "3",
                "Four": "4",
                "Five": "5",
            }
            rating_value = rating_map.get(rating.split()[-1], rating.split()[-1])

        self.items_scraped += 1
        yield {
            "title": title,
            "price": price,
            "rating": rating_value,
            "availability": availability,
            "category": category,
            "product_url": product_url,
        }
