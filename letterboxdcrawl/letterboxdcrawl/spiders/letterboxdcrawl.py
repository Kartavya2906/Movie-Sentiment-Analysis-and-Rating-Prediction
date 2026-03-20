from scrapy.spiders import CrawlSpider, Rule
from scrapy.linkextractors import LinkExtractor

class CrawlingSpider(CrawlSpider):
    name="lbdcrawler"
    allowed_domains=["letterboxd.com"]
    start_urls=["https://letterboxd.com/"]
    rules=(#Rule(LinkExtractor(allow=r"https://letterboxd.com/film/"),callback='parse_item',
            #follow=True),
             # Rule 1 — FOLLOW discovery pages
    #     Rule(
    #     LinkExtractor(
    #         allow=r"/films/page/\d+/",
    #     ),
    #     follow=True,
    # ),

    # Rule(
    #     LinkExtractor(
    #         allow=r"^/film/[^/]+/?$",
    #     ),
    #     callback="parse_item",
    # ),
    Rule(
    LinkExtractor(
        allow=r"^https://letterboxd\.com/film/[^/]+/?$"
    ),
    callback="parse_item",
    follow=True,
),
            )
    
    def parse_item(self, response):
        print("Visited:", response.url)
    