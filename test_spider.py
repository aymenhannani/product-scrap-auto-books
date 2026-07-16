from spider.spiders import BooksSpider

assert hasattr(BooksSpider, 'name')
assert BooksSpider.name == 'books'
assert BooksSpider.custom_settings['CLOSESPIDER_ITEMCOUNT'] == 1000
assert BooksSpider.custom_settings['FEED_OVERWRITE'] is True
print('Spider import OK')
