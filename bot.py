import requests
from bs4 import BeautifulSoup
import time
import os

TOKEN = os.getenv("TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

URL = "https://www.sponser.co.il/Forum.aspx?ForumId=1"
last_post_link = None

def send_telegram(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = {
        "chat_id": CHAT_ID,
        "text": message
    }
    requests.post(url, data=data)

def check_for_new_post():
    global last_post_link

    response = requests.get(URL)
    soup = BeautifulSoup(response.text, "html.parser")

    posts = soup.find_all("a")

    for post in posts:
        if "הדר" in post.text:
            link = "https://www.sponser.co.il/" + post.get("href")

            if last_post_link is None:
                last_post_link = link
                return

            if link != last_post_link:
                last_post_link = link
                send_telegram(f"📢 הודעה חדשה מהדר!\n{link}")
                print("נשלחה התראה")

while True:
    try:
        check_for_new_post()
        time.sleep(300)
    except Exception as e:
        print("שגיאה:", e)
        time.sleep(60)
