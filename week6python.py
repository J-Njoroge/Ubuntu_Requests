import os
import requests
from urllib.parse import urlparse

def fetch_image():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    try:
        # Prompt user for image URL
        url = input("Please enter the image URL: ").strip()

        if not url:
            print("No URL provided. Exiting.")
            return

        # Create directory if it doesn’t exist
        folder = "Fetched_Images"
        os.makedirs(folder, exist_ok=True)

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If filename is missing, generate one
        if not filename:
            filename = "downloaded_image.jpg"

        filepath = os.path.join(folder, filename)

        # Fetch the image using requests
        response = requests.get(url, stream=True)
        response.raise_for_status()  # handle HTTP errors

        # Save image in binary mode
        with open(filepath, "wb") as file:
            for chunk in response.iter_content(1024):
                file.write(chunk)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}\n")
        print("Connection strengthened. Community enriched.")

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print("Connection error. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print("The request timed out. Try again later.")
    except Exception as err:
        print(f"An error occurred: {err}")

if __name__ == "__main__":
    fetch_image()
