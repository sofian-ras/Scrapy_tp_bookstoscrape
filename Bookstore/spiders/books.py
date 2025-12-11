import scrapy

class BooksSpider(scrapy.Spider):
    name = "books"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["https://books.toscrape.com"]

    page_compteur = 1
    
    def parse(self, response):

        for book in response.css('article.product_pod'):

            title = book.css('h3 a::attr(title)').get()
            price = book.css('.price_color::text').get()
            rating_class = book.css('p::attr(class)').get()
            rating = rating_class.replace("star-rating ", "") if rating_class else None
            availability = book.css('.availability::text').get().strip()

            yield {
                "title": title,
                "price": price,
                "rating": rating,
                "availability": availability
            }

        
        if self.page_compteur < 3:
            next_page = response.css("li.next a::attr(href)").get()
            if next_page:
                self.page_compteur += 1
                yield response.follow(next_page, callback=self.parse)