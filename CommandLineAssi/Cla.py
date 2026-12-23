"""
first we will validate the token 
"""
import os
from dotenv import load_dotenv
#read the.env gile and load its values 
load_dotenv()
#retrieve the token by its name 
token = os.getenv("HF_TOKEN")
if token:
    print("Token is loaded successfully",token[:3])
else:
    print("No token is found,check that  .env file exists")