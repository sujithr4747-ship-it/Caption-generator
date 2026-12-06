# Social Media Caption Generator CLI

A Python command-line tool that uses the Google Gemini API to generate 3 distinct social media caption options for any topic and tone (`funny`, `professional`, or `casual`).

## Setup

1. Clone the repository:
   git clone https://github.com/sujithr4747-ship-it/caption-generator.git
   cd caption-generator

2. Create and activate a virtual environment:
   python -m venv venv
   .\venv\Scripts\Activate.ps1

3. Install dependencies:
   python -m pip install -r requirements.txt

4. Get a free Gemini API key:
   - Go to https://aistudio.google.com/apikey and create a free API key.
   - Create a `.env` file in the project root and add:
     GEMINI_API_KEY=your_api_key_here

## Usage

Run the script:
   python main.py

Enter a topic and tone when prompted. Type `quit` to exit.