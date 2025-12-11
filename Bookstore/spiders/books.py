import scrapy
from Bookstore.items import BookstoreItem

class BooksSpider(scrapy.Spider):
    name = "books"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["https://books.toscrape.com"]

    page_count = 1

    def parse(self, response):


        for book in response.css('article.product_pod'):
            item = BookstoreItem()

            item['title'] = book.css('h3 a::attr(title)').get()
            item['price'] = book.css('.price_color::text').get()
            rating_class = book.css('p::attr(class)').get()
            item['rating'] = rating_class.replace("star-rating ", "") if rating_class else None
            item['availability'] = book.css('.availability::text').get().strip()

            yield item

        if self.page_count < 3:
            next_page = response.css("li.next a::attr(href)").get()
            if next_page:
                self.page_count += 1
                yield response.follow(next_page, callback=self.parse)
