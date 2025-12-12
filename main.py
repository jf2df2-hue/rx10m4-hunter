import os
import requests
from linebot import LineBotApi
from linebot.models import TextSendMessage

CHANNEL_ACCESS_TOKEN = os.environ.get("LINE_CHANNEL_ACCESS_TOKEN")

line_bot_api = LineBotApi(CHANNEL_ACCESS_TOKEN)

def send_test():
    line_bot_api.push_message(
        os.environ.get("LINE_USER_ID"),
        TextSendMessage(text="✅ RX10M4 ハンター：テスト通知成功！")
    )

if __name__ == "__main__":
    send_test()
