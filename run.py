from time import sleep

import google.generativeai as genai
from google.api_core.exceptions import ResourceExhausted, GoogleAPICallError
import os
from PIL import Image
from dotenv import load_dotenv

# configuration
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
PATH_TO_IMAGES = r"C:\Users\PC\Pictures\business_card_images"

if not api_key:
    print("You need to put the api key in the .env file")
genai.configure(api_key=api_key)

if not os.path.exists("business_card_data.csv"):
    with open("business_card_data.csv", "w") as f:
        f.write("COMPANY, NAME, EMAIL, WEBSITE, NOTES")
        f.write("\n")


# Choose the model
model = genai.GenerativeModel("gemini-2.5-flash-lite")

# prompt preparation
prompt = """
View the image and extract the following information: Company, Name, Email, Website, Notes
I will provide a template for the output. Try to put the output into the placholders in csv format:
TEMPLATE: COMPANYNAME, EMAIL, WEBSITE, NOTES
"""

def extract_data_from_image(image_file):
    image = Image.open(image_file)
    print(f"Processing image {image_file}...")
    try:
        response = model.generate_content([prompt, image])
    except ResourceExhausted:
        print("Resource Exhausted. Waiting 1 min...")
        sleep(60)
        response = model.generate_content([prompt, image])
    text_output = response.candidates[0].content.parts[0].text.strip()
    print(f"Response: {text_output}")
    return text_output

def write_to_file(response):
    with open("business_card_data.csv", "a") as file:
        file.write(response)
        file.write("\n")

image_list = [file for file in os.listdir(PATH_TO_IMAGES)]
for image_file in image_list:
    full_path = os.path.join(PATH_TO_IMAGES, image_file)
    text_output = extract_data_from_image(full_path)
    write_to_file(text_output)




