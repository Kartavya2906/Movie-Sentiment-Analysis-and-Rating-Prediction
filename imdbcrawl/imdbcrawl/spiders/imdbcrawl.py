from scrapy.spiders import CrawlSpider, Rule
from scrapy.linkextractors import LinkExtractor

class CrawlingSpider(CrawlSpider):
    name="imdbcrawler"
    allowed_domains=['www.imdb.com']
    start_urls=['https://www.imdb.com']
    # rules = (
    #     Rule(LinkExtractor(allow=r'/title/tt'),callback='parse_item',
    #         follow=True),
    # )
    def start_requests(self):
        yield scrapy.Request(
            "https://www.imdb.com/",
            meta={"playwright": True},
            callback=self.parse
        )

    def parse(self, response):
        links = response.css("a[href*='/title/tt']::attr(href)").getall()

        for link in links:
            url = response.urljoin(link)
            print("Visited:", url)
    def parse_item(self, response):
        print("Visited:", response.url)
