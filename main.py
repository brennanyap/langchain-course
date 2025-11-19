import os

import numpy as np
from load_dotenv import load_dotenv

load_dotenv()

def main():
    print("Hello from langchain-course!")
    print(os.environ.get("OPENAI_API_KEY"))

if __name__ == "__main__":
    main()
