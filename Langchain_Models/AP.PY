from dotenv import load_dotenv
import os

load_dotenv()   # 🔥 YE LINE MISSING THI

print(os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN"))
print("Current Path:", os.getcwd())