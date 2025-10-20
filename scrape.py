# Import the necessary libraries
import requests  # For making HTTP requests to get the webpage content
from bs4 import BeautifulSoup  # For parsing the HTML and extracting data
import csv  # For writing the extracted data into a CSV file

# Define the URL of the website you want to scrape
URL = "http://quotes.toscrape.com"

# --- Step 1: Fetch the Webpage Content ---
# Send an HTTP GET request to the URL
print("Fetching the webpage...")
response = requests.get(URL)

# Check if the request was successful (status code 200)
if response.status_code == 200:
    print("Successfully fetched the webpage.")
    # Get the HTML content from the response
    html_content = response.content

    # --- Step 2: Parse the HTML with Beautiful Soup ---
    # Create a BeautifulSoup object to parse the HTML
    # 'html.parser' is the built-in Python HTML parser
    soup = BeautifulSoup(html_content, "html.parser")

    # --- Step 3: Find and Extract the Quotes and Authors ---
    print("Extracting quotes and authors...")
    # Create an empty list to store the quote data
    quotes_data = []

    # Find all the 'div' elements that have the class 'quote'
    # Each of these divs contains one quote, its author, and tags
    quote_elements = soup.find_all("div", class_="quote")

    # Loop through each found quote element to extract the details
    for quote_element in quote_elements:
        # Find the 'span' with class 'text' to get the quote text
        # .get_text() extracts the clean text from the tag
        text = quote_element.find("span", class_="text").get_text()

        # Find the 'small' with class 'author' to get the author's name
        author = quote_element.find("small", class_="author").get_text()

        # Append the extracted data as a dictionary to our list
        quotes_data.append({
            "text": text,
            "author": author
        })
    
    print(f"Found and extracted {len(quotes_data)} quotes.")

    # --- Step 4: Store the Data in a CSV File ---
    # Define the name of the output CSV file
    csv_filename = "quotes.csv"
    
    print(f"Saving data to {csv_filename}...")
    try:
        # Open the CSV file in write mode ('w')
        # newline='' prevents extra blank rows from being created
        # encoding='utf-8' handles special characters like the accent in ‘André’
        with open(csv_filename, "w", newline="", encoding="utf-8") as file:
            # Define the column headers for the CSV file
            fieldnames = ["text", "author"]
            
            # Create a DictWriter object which maps dictionaries to CSV rows
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            # Write the header row (e.g., 'text', 'author')
            writer.writeheader()

            # Write all the quote data rows from our list of dictionaries
            writer.writerows(quotes_data)
            
        print(f"Successfully saved text to {csv_filename}")

    except IOError:
        print(f"Error: Could not write to the file {csv_filename}.")

else:
    print(f"Failed to retrieve the webpage. Status code: {response.status_code}")