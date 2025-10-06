import random
import uuid
from datetime import datetime, timezone
from telegram import Bot
from telegram.error import TelegramError
import asyncio
import io  # For in-memory file

# Replace this with your bot token from BotFather
BOT_TOKEN = "7655812839:AAEYyKS8awzIK5wLvzuIpuGIx89PudMG12E"
USER_ID = 5939876512  # Your Telegram user ID
USERNAME = "nearby"  # Your username for txt files

bot = Bot(token=BOT_TOKEN)

# Data for generating entries (only USA now)
countries = {
    "USA": {
        "cities": [
            "New York","Los Angeles","Chicago","Houston","Phoenix","Philadelphia","San Antonio","San Diego","Dallas",
            "Jacksonville","Fort Worth","San Jose","Austin","Charlotte","Columbus","Indianapolis","San Francisco",
            "Seattle","Denver","Oklahoma City","Nashville","Washington","El Paso","Las Vegas","Boston","Detroit",
            "Louisville","Portland","Memphis","Baltimore","Milwaukee","Albuquerque","Tucson","Fresno","Sacramento",
            "Atlanta","Mesa","Kansas City","Raleigh","Colorado Springs","Omaha","Miami","Virginia Beach","Long Beach",
            "Oakland","Minneapolis","Bakersfield","Tulsa","Tampa","Arlington","Aurora","Wichita","Cleveland",
            "New Orleans","Henderson","Honolulu","Anaheim","Orlando","Lexington","Stockton","Riverside","Irvine",
            "Corpus Christi","Newark","Santa Ana","Cincinnati","Pittsburgh","Saint Paul","Greensboro","Jersey City",
            "Durham","Lincoln","North Las Vegas","Plano","Anchorage","Gilbert","Madison","Reno","Chandler","St. Louis",
            "Chula Vista","Buffalo","Fort Wayne","Lubbock","St. Petersburg","Toledo","Laredo","Port St. Lucie","Glendale",
            "Irving","Winston-Salem","Chesapeake","Garland","Scottsdale","Boise","Hialeah","Frisco","Richmond",
            "Cape Coral","Norfolk","Spokane","Huntsville","Santa Clarita","Tacoma","Fremont","McKinney","San Bernardino",
            "Baton Rouge","Modesto","Fontana","Salt Lake City","Moreno Valley","Des Moines","Worcester","Yonkers",
            "Fayetteville","Sioux Falls","Grand Prairie","Rochester","Tallahassee","Little Rock","Amarillo",
            "Overland Park","Columbus","Augusta","Mobile","Oxnard","Grand Rapids","Peoria","Vancouver","Knoxville",
            "Birmingham","Montgomery","Providence","Huntington Beach","Brownsville","Chattanooga","Fort Lauderdale",
            "Tempe","Akron","Glendale","Clarksville","Ontario","Newport News","Elk Grove","Cary","Aurora","Salem",
            "Pembroke Pines","Eugene","Santa Rosa","Rancho Cucamonga","Shreveport","Garden Grove","Oceanside",
            "Fort Collins","Springfield","Murfreesboro","Surprise","Lancaster","Denton","Roseville","Palmdale",
            "Corona","Salinas","Killeen","Paterson","Alexandria","Hollywood","Hayward","Charleston","Macon","Lakewood",
            "Sunnyvale","Kansas City","Springfield","Bellevue","Naperville","Joliet","Bridgeport","Mesquite","Pasadena",
            "Olathe","Escondido","Savannah","McAllen","Gainesville","Pomona","Rockford","Thornton","Waco","Visalia",
            "Syracuse","Columbia","Midland","Miramar","Palm Bay","Lakewood","Jackson","Coral Springs","Victorville",
            "Elizabeth","Fullerton","Meridian","Torrance","Stamford","West Valley City","Orange","Cedar Rapids","Warren",
            "Hampton","New Haven","Pasadena","Kent","Dayton","Fargo","Lewisville","Carrollton","Round Rock",
            "Sterling Heights","Santa Clara","Norman","Columbia","Abilene","Pearland","Athens","College Station","Clovis",
            "West Palm Beach","Allentown","North Charleston","Simi Valley","Topeka","Wilmington","Lakeland","Thousand Oaks",
            "Concord","Rochester","Vallejo","Ann Arbor","Broken Arrow","Fairfield","Lafayette","Hartford","Arvada",
            "Berkeley","Independence","Billings","Cambridge","Lowell","Odessa","High Point","League City","Antioch",
            "Richardson","Goodyear","Pompano Beach","Nampa","Menifee","Las Cruces"
        ],
        "isps": [
            "Comcast Xfinity","AT&T Internet","Verizon FiOS","Spectrum","Cox Communications","Frontier","Starlink",
            "T-Mobile Home Internet","Google Fiber","Windstream","Mediacom","Altice USA (Optimum)","Lumen Technologies (CenturyLink)",
            "Consolidated Communications","Cable One","Viasat","HughesNet","EarthLink","TDS Telecom","Astound Broadband",
            "RCN","Breezeline","Ziply Fiber","WOW! (WideOpenWest)","Rise Broadband","Shentel","Ting Internet",
            "Hotwire Communications","Planet Networks","Sonic.net","USA Communications","PenTeleData","Google Fiber Webpass",
            "Starry Internet","Midco Communications","Alaska Communications","Hawaiian Telcom","Frontier Communications",
            "Kinetic by Windstream","T-Mobile Fiber","Brightspeed","Viasat Internet","HughesNet Satellite Internet",
            "EarthLink Internet","TDS Telecom Internet","Astound Broadband Internet","RCN Internet","Breezeline Internet",
            "Ziply Fiber Internet","WOW! Internet","Rise Broadband Internet","Shentel Internet","Ting Internet Service",
            "Hotwire Communications Internet","Planet Networks Internet","Sonic.net Internet","USA Communications Internet",
            "PenTeleData Internet","Google Fiber Webpass Internet","Starry Internet Service","Midco Communications Internet",
            "Alaska Communications Internet","Hawaiian Telcom Internet"
        ]
    }
}

browsers = [
    "Chrome 100.0", "Chrome 101.0", "Chrome 102.0", "Chrome 110.0", "Chrome 115.0", "Chrome 118.0",
    "Chrome Mobile 100.0", "Chrome Mobile 110.0", "Chrome Mobile 118.0",
    "Firefox 100.0", "Firefox 110.0", "Firefox 115.0", "Firefox 119.0",
    "Edge 100.0", "Edge 110.0", "Edge 115.0", "Edge 119.0",
    "Safari 14.0", "Safari 15.0", "Safari 16.0", "Safari 17.0", "Safari 17.4",
    "Opera 85.0", "Opera 90.0", "Opera 95.0",
    "Firefox Mobile 110.0", "Firefox Mobile 119.0", "Samsung Internet 18.0", "Samsung Internet 19.0",
    "Opera Mobile 74.0", "Opera Mobile 75.0"
]

platform_user_agents = {
    "Windows 7": ["Mozilla/5.0 (Windows NT 6.1; Win64; x64) ... Firefox/100.0"],
    "Windows 8": ["Mozilla/5.0 (Windows NT 6.2; Win64; x64) ... Chrome/100.0"],
    "Windows 8.1": ["Mozilla/5.0 (Windows NT 6.3; Win64; x64) ... Edge/100.0"],
    "Windows 10": [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/100.0.4896.127 Safari/537.36",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:100.0) Gecko/20100101 Firefox/100.0",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/... Edg/118.0.2088.61"
    ],
    "Windows 11": [
        "Mozilla/5.0 (Windows NT 11.0; Win64; x64) AppleWebKit/537.36 Chrome/115.0.5790.102 Safari/537.36",
        "Mozilla/5.0 (Windows NT 11.0; Win64; x64; rv:110.0) Gecko/20100101 Firefox/110.0"
    ],
}

def generate_ip():
    return ".".join(str(random.randint(1, 255)) for _ in range(4))

def generate_entry():
    country = "USA"
    city = random.choice(countries[country]["cities"])
    isp = random.choice(countries[country]["isps"])
    ip = generate_ip()
    platform = random.choice(list(platform_user_agents.keys()))
    user_agent = random.choice(platform_user_agents[platform])
    browser = random.choice(browsers)
    session_id = str(uuid.uuid4())
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    entry = f"""
⚠️ INFO: Submitted L0G!N to your page  
[+] TIMESTAMP: {timestamp}  

| +iP iNFO+  
| IP ADDRESS: {ip}  
| LOCATION: {city}, {country}  
| ISP: {isp}  

| +DEVICE INFO+  
| BROWSER: {browser}  
| PLATFORM: {platform}  
| USER AGENT: {user_agent}  

| +SESSION META+  
| SESSION ID: {session_id}  
"""
    return entry, timestamp.replace(":", "-").replace(" ", "_")

async def main():
    while True:
        try:
            log_entry, timestamp_for_file = generate_entry()

            # Send message
            await bot.send_message(chat_id=USER_ID, text=log_entry)
            print("Sent log for USA")

            # Send as in-memory file
            filename = f"{USERNAME}_{timestamp_for_file}.txt"
            file_bytes = io.BytesIO(log_entry.encode("utf-8"))
            await bot.send_document(chat_id=USER_ID, document=file_bytes, filename=filename)
            print(f"Sent log file: {filename}")

            await asyncio.sleep(120)  # 2 minutes

        except TelegramError as e:
            print(f"Telegram error: {e}")
            await asyncio.sleep(10)
        except Exception as e:
            print(f"Error: {e}")
            await asyncio.sleep(10)

asyncio.run(main())

