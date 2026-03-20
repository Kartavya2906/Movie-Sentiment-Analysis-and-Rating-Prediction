from scrapy.spiders import CrawlSpider, Rule
from scrapy.linkextractors import LinkExtractor

class CrawlingSpider(CrawlSpider):
    name="tmdbcrawler"
    allowed_domains=["themoviedb.org"]
    start_urls=["https://www.themoviedb.org/"]
    rules=(Rule(LinkExtractor(allow=r"/movie/"),callback='parse_item',
            follow=True),)
    def parse_item(self, response):
        print("Visited:", response.url)
    