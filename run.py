import os
from pathlib import Path

from scrapy.crawler import CrawlerProcess
from scrapy.utils.project import get_project_settings

from spider.spiders import BooksSpider


def export_to_excel(csv_path: Path, xlsx_path: Path) -> None:
    import pandas as pd

    df = pd.read_csv(csv_path)
    df.to_excel(xlsx_path, index=False)


def main() -> None:
    project_dir = Path(__file__).resolve().parent
    os.chdir(project_dir)

    settings = get_project_settings()
    settings.set("FEED_URI", str(project_dir / "products.csv"))
    settings.set("FEED_FORMAT", "csv")
    settings.set("FEED_EXPORT_FIELDS", ["title", "price", "rating", "availability", "category", "product_url"])
    settings.set("FEED_OVERWRITE", True)
    settings.set("FEED_EXPORT_ENCODING", "utf-8")
    settings.set("CLOSESPIDER_ITEMCOUNT", 1000)
    settings.set("ROBOTSTXT_OBEY", False)
    settings.set("DOWNLOAD_DELAY", 0.1)
    settings.set("CONCURRENT_REQUESTS", 8)

    csv_path = project_dir / "products.csv"
    xlsx_path = project_dir / "products.xlsx"
    if csv_path.exists():
        csv_path.unlink()
    if xlsx_path.exists():
        xlsx_path.unlink()

    process = CrawlerProcess(settings)
    process.crawl(BooksSpider)
    process.start()

    if csv_path.exists():
        export_to_excel(csv_path, xlsx_path)


if __name__ == "__main__":
    main()
