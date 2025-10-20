import pandas as pd
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

def summarize_csv_data(csv_filepath="quotes.csv"):
    
    print("--- Running AI Summarizer Agent ---")

    # --- Step 1: Check if the data file exists ---
    if not os.path.exists(csv_filepath):
        print(f"Error: The file '{csv_filepath}' was not found.")
        print("Please run the 'scraper.py' script first to generate the data file.")
        return

    # --- Step 2: Configure the AI Model ---
    try:
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("API Key not found. Please set the GEMINI_API_KEY environment variable.")
        genai.configure(api_key=api_key)
    except Exception as e:
        print(f"Configuration error: {e}")
        return

    # --- Step 3: Read and Prepare Data ---
    try:
        print(f"Reading data from '{csv_filepath}'...")
        df = pd.read_csv(csv_filepath)
        
        # Combine all quotes into a single block of text
        all_quotes_text = "\n---\n".join(df['text'])
        
        if not all_quotes_text:
            print("The CSV file is empty or does not contain any text in the 'text' column.")
            return

    except (FileNotFoundError, pd.errors.EmptyDataError, KeyError) as e:
        print(f"Error reading or processing the CSV file: {e}")
        return

    # --- Step 4: Generate the Summary ---
    print("Sending data to the AI for summarization...")
    model = genai.GenerativeModel('gemini-2.5-pro')
    
    prompt = f"""
    You are an expert literary analyst. Summarize the following.

    Quotes:
    {all_quotes_text}
    """

    try:
        response = model.generate_content(prompt)
        print("\n==============================")
        print("   AI Summary of Quotes")
        print("==============================")
        print(response.text)
        print("==============================\n")

    except Exception as e:
        print(f"An error occurred while communicating with the AI model: {e}")


# This block runs the summarizer when the script is executed directly
if __name__ == "__main__":
    summarize_csv_data() # By default, it looks for 'quotes.csv'