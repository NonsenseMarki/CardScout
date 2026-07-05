import os
import time
from bs4 import BeautifulSoup
from dotenv import load_dotenv
load_dotenv()
carta = os.getenv("CARTA_OBJETIVO")
print(carta)