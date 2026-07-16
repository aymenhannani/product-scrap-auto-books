BOT_NAME = "spider"
SPIDER_MODULES = ["spider.spiders"]
NEWSPIDER_MODULE = "spider.spiders"
ROBOTSTXT_OBEY = False
DOWNLOAD_DELAY = 0.5
DEFAULT_REQUEST_HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en",
}
