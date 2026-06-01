import os
import pyshorteners
import re
import sys
import socket




def home_logo():
    logo = r"""
    __  ______   _____ __ ____  ______  __ 
   /  |/  /   | / ___// //_/ / / / __ \/ / 
  / /|_/ / /| | \__ \/ ,< / / / / /_/ / /  
 / /  / / ___ |___/ / /| / /_/ / _, _/ /___
/_/  /_/_/  |_/____/_/ |_\____/_/ |_/_____/
    """

    green = "\033[32m"
    reset = "\033[0m"

    print(green + logo + reset)

def validate_url(url):
    url = url.strip().lower()
    if url.startswith(("http://", "https://")):
        return url
    return ""

def validate_domain(domain):
    return bool(re.match(r'^[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}$', domain))

def internet_connection():
    try:
        socket.create_connection(("1.1.1.1", 53), timeout=3)
        return True
    except OSError:
        return False

def validate_phishing_keyword(keyword):
    return bool(re.fullmatch(r"[A-Za-z0-9_-]+", keyword))

def shortener_service(url):
    s = pyshorteners.Shortener()
    short_url = s.dagd.short(url)
    return short_url


def combiner(masked_url, domain_name, phishing_keyword):
    prefix, suffix = masked_url.split("://")
    keyword = f"-{phishing_keyword}" if phishing_keyword else ""
    return f"{prefix}://{domain_name}{keyword}@{suffix}"



def urlmask():
    if not internet_connection():
        print("[!]No Internet Connection")
        return

    try:
        raw_url = input("\n[+] Target URL [e.g., https://site.com]: ").strip()
        target_url = validate_url(raw_url)
        
        while not target_url:
            print("\n[!] Invalid URL format.")
            raw_url = input("\n[+] Target URL [e.g., https://site.com]: ").strip()
            target_url = validate_url(raw_url)

        masked_base = shortener_service(target_url)
        if masked_base == "error": return


        fake_domain = input("\n[+] Masking Domain [e.g., google.com]: ").strip().lower()
        while not validate_domain(fake_domain):
            print("\n[!] Invalid Domain format.")
            fake_domain = input("\n[+] Masking Domain [e.g., google.com]: ").strip().lower()

        phishing_key = input("\n[+] Add phishing keyword? [y/n]: ").lower()
        keyword = ""
        if phishing_key == 'y':
            keyword = input("\n[+] Keyword [e.g., login, free]: ").strip().lower()
            while not validate_phishing_keyword(keyword):
                print("\n[!] Invalid Keyword.")
                keyword = input("\n[+] Keyword [e.g., login, free]: ").strip().lower()


        final_url = combiner(masked_base, fake_domain, keyword)

        print(f"\n[+] Masked URL=> {final_url}\n")

    except KeyboardInterrupt:
        print("\n\n[!] Exit")
        sys.exit()

if __name__ == "__main__":

    os.system('cls' if os.name == 'nt' else 'clear')

    home_logo()

    if len(sys.argv) > 1 and sys.argv[1] == "about":
        sys.exit()

    urlmask()

