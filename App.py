# File: cookie_to_token.py
import requests, re, os
from colorama import init, Fore, Style
init(autoreset=True)

print(Fore.RED + Style.BRIGHT + """
   COOKIE → EAAG TOKEN 2025
   C_USER + XS SE DIRECT TOKEN
""")

c_user = input(Fore.CYAN + "c_user daal → ").strip()
xs = input(Fore.CYAN + "xs daal → ").strip()

if not c_user or not xs:
    print(Fore.RED + "Cookies galat hain bc!")
    exit()

cookies = {"c_user": c_user, "xs": xs}
headers = {"User-Agent": "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36"}

print(Fore.YELLOW + "Token nikaal raha hu...")

try:
    r = requests.get("https://graph.facebook.com/me?access_token=anything", cookies=cookies, headers=headers, allow_redirects=True, timeout=15)
    
    if "access_token=" in r.url:
        token = re.search(r'access_token=([^&]+)', r.url).group(1)
        if token.startswith("EAAG") or token.startswith("EAAA"):
            print(Fore.GREEN + "LIVE HAI MADARCHOD!")
            print(Fore.CYAN + Style.BRIGHT + f"\n{token}\n")
            open("COOKIE_TOKENS.txt", "a").write(f"{c_user}|{xs}|{token}\n")
            print(Fore.RED + "Token save ho gaya – ab dost ke tool mein daal!")
        else:
            print(Fore.RED + "Limited token mila")
    else:
        print(Fore.RED + "Token nahi mila – cookies dead hain")
except Exception as e:
    print(Fore.RED + f"Error: {str(e)}")

print(Fore.MAGENTA + "Done bhai!")
