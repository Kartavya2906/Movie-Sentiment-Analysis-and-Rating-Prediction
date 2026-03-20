from scrapy.spiders import CrawlSpider, Rule
from scrapy.linkextractors import LinkExtractor

class CrawlingSpider(CrawlSpider):
    name="rtcrawler"
    allowed_domains=["rottentomatoes.com"]
    start_urls=["https://www.rottentomatoes.com"]
    rules=(Rule(LinkExtractor(allow=r"/m/"),callback='parse_item_m',
            follow=True),
            Rule(LinkExtractor(allow=r"/tv/"),callback='parse_item_tv',
            follow=True),)
    def parse_item_m(self, response):
        print("Visited movie:", response.url)
        yield{
            'Title':response.css(".media-hero-wrap rt-text::text").getall()[1],
            # 'Eligibility':response.css(".media-hero-wrap rt-text::text").getall()[2],
            # 'Release Date':" ".join((response.css(".media-hero-wrap rt-text::text").getall()[3]).split()[-2:]),
            # "Duration":response.css(".media-hero-wrap rt-text::text").getall()[4].split(),
            # "Genre":response.css(".media-hero-wrap rt-text::text").getall()[5:-2],
            "Rating Score(Tomatometer)":float(response.css(".media-scorecard.no-border rt-text::text").getall()[0][:-1])/100,
            "Rating Score(Popcornmeter)":float(response.css(".media-scorecard.no-border rt-text::text").getall()[2][:-1])/100,
            "Description":response.css(".media-scorecard.no-border rt-text::text").getall()[4].strip(),
            "Cast&Crew":[[response.css(".content-wrap p::text").getall()[i],response.css(".content-wrap p::text").getall()[i+1]] for i in range(0,len(response.css(".content-wrap p::text").getall()),2)],
            "Info":[[response.css(".category-wrap dt rt-text::text").getall()],[response.css(".category-wrap dd rt-link::text").getall()],[response.css(".category-wrap dd rt-text::text").getall()]]
        }
    def parse_item_tv(self,response):
        print("Visited tv: ",response.url)
        yield{
            'Title':response.css(".media-hero-wrap rt-text::text").getall()[1],
            'Next Ep':" ".join((response.css(".media-hero-wrap rt-text::text").getall()[2]).split()[-2:]),
            "Genre":response.css(".media-hero-wrap rt-text::text").getall()[3:-2],
            "Rating Score(Tomatometer)":float(response.css(".media-scorecard.no-border rt-text::text").getall()[0][:-1])/100,
            "Rating Score(Popcornmeter)":float(response.css(".media-scorecard.no-border rt-text::text").getall()[2][:-1])/100,
            "Cast&Crew":[[response.css(".content-wrap p::text").getall()[i],response.css(".content-wrap p::text").getall()[i+1]] for i in range(0,len(response.css(".content-wrap p::text").getall()),2)],
            "Info":[[response.css(".category-wrap dt rt-text::text").getall()],[response.css(".category-wrap dd rt-link::text").getall()],[response.css(".category-wrap dd rt-text::text").getall()]]
        }