from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import random
import string
import requests

# ==================== CONFIG ====================
TARGET_USERNAME = "@z.88t3"   # CHANGE ÇA
NUM_ACCOUNTS = 8
HEADLESS = False  # Mets True une fois que ça marche

def random_str(length=10):
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))

def get_temp_mail():
    try:
        email = f"boost{random_str(8)}@mail.tm"
        requests.post("https://api.mail.tm/accounts", json={
            "address": email,
            "password": "Pass123!"
        })
        print(f"[+] Email créé → {email}")
        return email
    except:
        return f"temp{random_str(8)}@mail.tm"

def setup_driver():
    opts = Options()
    if HEADLESS:
        opts.add_argument("--headless")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-blink-features=AutomationControlled")
    opts.add_experimental_option("excludeSwitches", ["enable-automation"])
    opts.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
    return webdriver.Chrome(options=opts)

def create_tiktok_account(driver, email):
    driver.get("https://www.tiktok.com/signup")
    time.sleep(6)
    
    try:
        # Choisir inscription par email
        driver.find_element(By.XPATH, "//div[contains(text(),'email') or contains(text(),'Email')]").click()
        time.sleep(3)
        
        driver.find_element(By.NAME, "email").send_keys(email)
        driver.find_element(By.XPATH, "//button").click()
        time.sleep(5)
        
        # Username
        username = "nightcord" + random_str(6)
        driver.find_element(By.NAME, "username").send_keys(username)
        time.sleep(2)
        
        # Password
        pwd = "Pass" + random_str(9) + "!"
        driver.find_element(By.NAME, "password").send_keys(pwd)
        driver.find_element(By.XPATH, "//button[contains(text(),'Suivant') or contains(text(),'Next')]").click()
        
        print(f"[+] Compte TikTok créé : @{username} | {email}")
        return username
    except Exception as e:
        print("[-] Erreur lors de la création :", e)
        return None

def follow_target(driver):
    driver.get(f"https://www.tiktok.com/{TARGET_USERNAME.replace('@','')}")
    time.sleep(5)
    try:
        follow_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'follow') or contains(text(), 'Follow')]"))
        )
        follow_btn.click()
        print(f"[+] Follow envoyé à {TARGET_USERNAME}")
        time.sleep(3)
    except:
        print("[-] Impossible de follow")

# ===================== MAIN =====================
print(f"🚀 TikBoost Full Auto - {NUM_ACCOUNTS} comptes pour {TARGET_USERNAME}")

for i in range(NUM_ACCOUNTS):
    print(f"\n=== Compte {i+1}/{NUM_ACCOUNTS} ===")
    driver = setup_driver()
    
    email = get_temp_mail()
    create_tiktok_account(driver, email)
    time.sleep(4)
    follow_target(driver)
    
    driver.quit()
    time.sleep(random.randint(25, 60))  # Pause anti-détection

print("\n✅ Script terminé. Vérifie tes followers sur TikTok.")