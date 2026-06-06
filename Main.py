from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests
from bs4 import BeautifulSoup

app = FastAPI()

# Bolt.new se connection ke liye CORS setting
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_priceoye_details():
    url = "https://priceoye.pk/mobiles/infinix/infinix-hot-40"
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 1. Live Price nikalna
        price_tag = soup.find("span", {"class": "price"}) or soup.find("div", {"class": "product-price"})
        price = price_tag.text.strip() if price_tag else "N/A"
        
        # 2. Live Product Name nikalna
        name_tag = soup.find("h1", {"class": "product-title"}) or soup.find("h1")
        name = name_tag.text.strip() if name_tag else "Infinix Hot 40"
        
        # 3. Live Picture URL nikalna
        # PriceOye ke image tag se 'src' ya lazy-load wala link uthana
        img_tag = soup.find("div", {"class": "product-image"}).find("img") or soup.find("img", {"class": "main-product-img"})
        image_url = img_tag.get("src") or img_tag.get("data-src") if img_tag else "No Image Found"
        
        return {"name": name, "price": price, "image": image_url}
    except:
        return {"name": "Infinix Hot 40", "price": "Error", "image": "Error"}

# --- API ENDPOINT ---
@app.get("/get-mobile-data")
def mobile_data():
    data = get_priceoye_details()
    return {
        "status": "success",
        "mobile_name": data["name"],
        "live_price": data["price"],
        "picture_url": data["image"]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
  
