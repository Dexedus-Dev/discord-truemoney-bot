from websocket import WebSocket
from json import dumps, loads
from threading import Thread
from time import sleep
from re import match
from curl_cffi import requests

phone = "เบอร์"
token = "โทเคน"

def redeem_voucher(mobile, link):
    voucher_hash = link.split("?v=")[1]
    url = f"https://gift.truemoney.com/campaign/vouchers/{voucher_hash}/redeem"

    headers = {
        "accept": "application/json",
        "content-type": "application/json",
        "origin": "https://gift.truemoney.com",
        "referer": "https://gift.truemoney.com/campaign/card",
    }

    r = requests.post(url, headers=headers, json={
        "mobile": mobile,
        "voucher_hash": voucher_hash
    }, impersonate="chrome110")

    print("✅", r.status_code)
    print("Response:", r.text)
    return r

class sockets(WebSocket):
    def __init__(self, tokens):
        super().__init__()
        self.tokens = tokens

    def send_hb(self, heartbeat_interval: float):
        while True:
            sleep(heartbeat_interval)
            self.send(dumps({"op":1,"d":None}))

    def on_message(self):
        self.connect("wss://gateway.discord.gg/?encoding=json&v=9&compress=json")
        heartbeat_interval = loads(self.recv())['d']['heartbeat_interval'] / 1000
        self.send(dumps({"op":2,"d":{"token": self.tokens,"capabilities": 253,"properties":{"os":"Windows","browser":"Chrome","device":"","system_locale":"en-US","browser_user_agent":"Mozilla/5.0","browser_version":"96.0.4664.113","os_version":"10","referrer":"","referring_domain":"","referrer_current":"","referring_domain_current":"","release_channel":"stable","client_build_number":109190,"client_event_source":None},"compress":False}}))
        Thread(target=self.send_hb,args=(heartbeat_interval,)).start()

        while True:
            data = loads(self.recv())
            if data['t'] == 'MESSAGE_CREATE':
                message = data['d']['content']
                if match(r"https:\/\/gift\.truemoney\.com\/campaign\/\?v=+[a-zA-Z0-9]{18}", message):
                    print("FOUND VOUCHER")
                    redeem_voucher(phone, message)
                else:
                    print(message)

gateway = sockets(token)
Thread(target=gateway.on_message).start()