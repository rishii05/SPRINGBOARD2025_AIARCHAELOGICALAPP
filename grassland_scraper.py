from icrawler.builtin import GoogleImageCrawler

queries = [
    "aerial view grassland",
    "grassland aerial photography",
    "drone shot of grassland",
    "grassland top view",
    "meadow aerial view",
    "savanna aerial photography",
    "pasture aerial drone"
]

google_crawler = GoogleImageCrawler(storage={'root_dir': 'grassland_aerial'})

# Split total target across queries
target_images = 200
per_query = target_images // len(queries)

for q in queries:
    google_crawler.crawl(
        keyword=q,
        max_num=per_query,
        filters={
            'size': 'large',
            'type': 'photo'
        }
    )
