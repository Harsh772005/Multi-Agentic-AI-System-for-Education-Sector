# # # import os
# # # import requests
# # # from dotenv import load_dotenv

# # # load_dotenv()

# # # API_KEY = os.getenv("GOOGLE_API_KEY")
# # # SEARCH_ENGINE_ID = os.getenv("GOOGLE_CSE_ID")

# # # def fetch_images(query, num_images=1):
# # #     url = "https://www.googleapis.com/customsearch/v1"
# # #     params = {
# # #         "q": query,
# # #         "cx": SEARCH_ENGINE_ID,
# # #         "key": API_KEY,
# # #         "searchType": "image",
# # #         "num": num_images,
# # #         "safe": "active"
# # #     }

# # #     response = requests.get(url, params=params)
# # #     results = response.json()

# # #     image_urls = []
# # #     if "items" in results:
# # #         for item in results["items"]:
# # #             image_urls.append(item["link"])

# # #     return image_urls

# # # def download_images(query, save_dir="images", num_images=1):
# # #     os.makedirs(save_dir, exist_ok=True)
# # #     image_urls = fetch_images(query, num_images)

# # #     for idx, url in enumerate(image_urls):
# # #         try:
# # #             response = requests.get(url)
# # #             ext = url.split(".")[-1].split("?")[0]  # get file extension
# # #             filename = os.path.join(save_dir, f"{query.replace(' ', '_')}_{idx}.{ext}")
# # #             with open(filename, "wb") as f:
# # #                 f.write(response.content)
# # #             print(f"✅ Downloaded: {filename}")
# # #         except Exception as e:
# # #             print(f"❌ Failed to download {url}: {e}")





# # # image_search_google.py

# # import os
# # import requests
# # from urllib.parse import quote_plus

# # # Add your API key and CSE ID
# # API_KEY = "AIzaSyCQ2JF-5i2z-IDINMsURZEJb7vkEjwxZp4"
# # CSE_ID = "15496b40e38dd41d6"

# # def fetch_images(query, num_images=1, save_dir="downloaded_images", topic="general"):
# #     query_encoded = quote_plus(query)
# #     url = f"https://www.googleapis.com/customsearch/v1?q={query_encoded}&cx={CSE_ID}&key={API_KEY}&searchType=image&num={num_images}"

# #     try:
# #         response = requests.get(url)
# #         data = response.json()
# #         items = data.get("items", [])
# #         if not items:
# #             print(f"❌ No images found for '{query}'")
# #             return []

# #         os.makedirs(f"{save_dir}/{topic}", exist_ok=True)
# #         paths = []

# #         for i, item in enumerate(items):
# #             image_url = item["link"]
# #             extension = os.path.splitext(image_url)[1].split('?')[0] or ".jpg"
# #             filename = f"{topic}_{query.replace(' ', '_')}_{i}{extension}"
# #             filepath = os.path.join(save_dir, topic, filename)

# #             try:
# #                 img_data = requests.get(image_url).content
# #                 with open(filepath, "wb") as f:
# #                     f.write(img_data)
# #                 print(f"✅ Saved: {filepath}")
# #                 paths.append(filepath)
# #             except Exception as e:
# #                 print(f"⚠️ Failed to download {image_url}: {e}")

# #         return paths
# #     except Exception as e:
# #         print(f"❌ Failed image search API request: {e}")
# #         return []







# import os
# import requests
# from googleapiclient.discovery import build
# from PIL import Image
# from io import BytesIO

# def fetch_and_store_images(query, topic, subpoint_index, num_images=1):
#     api_key = "AIzaSyCQ2JF-5i2z-IDINMsURZEJb7vkEjwxZp4"
#     search_engine_id = "15496b40e38dd41d6"
    
#     service = build("customsearch", "v1", developerKey=api_key)
#     response = service.cse().list(
#         q=query,
#         cx=search_engine_id,
#         searchType="image",
#         num=num_images,
#         safe="active"
#     ).execute()

#     if not os.path.exists(f"images/{topic}"):
#         os.makedirs(f"images/{topic}")
    
#     try:
#         for i, item in enumerate(response['items']):
#             image_url = item['link']
#             image_data = requests.get(image_url).content
#             image = Image.open(BytesIO(image_data)).convert("RGB")
#             filename = f"images/{topic}/{subpoint_index}_{query.replace(' ', '_')}.jpg"
#             image.save(filename)
#             print(f"✅ Saved image: {filename}")
#             break  # Only saving 1 image for now
#     except Exception as e:
#         print(f"❌ Failed to download image: {e}")





# scripts/image_search_google.py
import os
import requests
from googleapiclient.discovery import build
from PIL import Image
from io import BytesIO

API_KEY = "AIzaSyCQ2JF-5i2z-IDINMsURZEJb7vkEjwxZp4"
CSE_ID = "15496b40e38dd41d6"
def fetch_and_store_images(query, topic, subpoint_index, num_images=1, output_base_dir="images"):
    out_dir = os.path.normpath(os.path.join(output_base_dir, topic))
    os.makedirs(out_dir, exist_ok=True)
    service = build("customsearch", "v1", developerKey=API_KEY)
    resp = service.cse().list(q=query, cx=CSE_ID, searchType="image", num=num_images, safe="active").execute()
    try:
        for item in resp.get("items", []):
            img_url = item["link"]
            img_data = requests.get(img_url).content
            img = Image.open(BytesIO(img_data)).convert("RGB")
            idx = str(subpoint_index).zfill(2)
            fname = os.path.normpath(os.path.join(out_dir, f"{idx}_{query.replace(' ', '_')}.jpg"))
            img.save(fname)
            print(f"✅ Saved image: {fname}")
            break
    except Exception as e:
        print(f"❌ Failed downloading image: {e}")
