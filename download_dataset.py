from icrawler.builtin import BingImageCrawler

diseases = {
    "cotton_bacterial_blight": "cotton bacterial blight leaf disease",
    "cotton_leaf_curl": "cotton leaf curl virus leaf",
    "cotton_fusarium_wilt": "cotton fusarium wilt plant",
    "cotton_verticillium_wilt": "cotton verticillium wilt leaf",
    "cotton_leaf_spot": "cotton leaf spot disease",

    "rice_blast": "rice blast disease leaf",
    "rice_bacterial_leaf_blight": "rice bacterial leaf blight",
    "rice_sheath_blight": "rice sheath blight disease",
    "rice_brown_spot": "rice brown spot disease leaf",
    "rice_tungro": "rice tungro virus rice plant",

    "chilli_leaf_curl": "chilli leaf curl virus leaf",
    "chilli_anthracnose": "chilli anthracnose disease fruit",
    "chilli_powdery_mildew": "chilli powdery mildew leaf",
    "chilli_bacterial_leaf_spot": "chilli bacterial leaf spot leaf",
    "chilli_mosaic": "chilli mosaic virus leaf"
}

for folder, keyword in diseases.items():
    print(f"Downloading images for {folder}...")

    crawler = BingImageCrawler(
        storage={'root_dir': f'dataset/{folder}'}
    )

    crawler.crawl(
        keyword=keyword,
        max_num=30
    )

print("Dataset download complete!")