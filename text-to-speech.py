from gtts import gTTS
import os
import pandas as pd

# Install required packages
# pip install gtts pandas openpyxl

def text_to_audio(text, filename, language="en"):
    tts = gTTS(text=text, lang=language, slow=False)
    tts.save(filename)
    print(f"Audio saved as {filename}")

if __name__ == "__main__":
    file_path = "C:\Users\shara\Downloads\Wildfire_Sentences.xlsx"
    df = pd.read_excel(file_path)
    
    for index, row in df.iterrows():
        text = str(row["Text"])  # Column name should be 'Text'
        filename = f"{row['Name']}.mp3"  # Column name should be 'Name'
        text_to_audio(text, filename)
    
    print("Conversion completed for all entries in the Excel file.")
