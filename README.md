Forsa WhatsApp Chatbot (2022)
An automated WhatsApp chatbot built in 2022 to provide information and support for the Moroccan "Forsa" entrepreneurial program. This project leverages desktop automation and natural language processing to interact with users on WhatsApp Web automatically.

📋 Project Overview
This project creates an AI-powered assistant that operates within WhatsApp Web. It is specifically tailored to answer frequently asked questions about the Forsa program, a government initiative in Morocco designed to support entrepreneurs, the self-employed, and small business founders.

The bot automatically detects new messages, processes them using an intent classification model, and posts the appropriate, pre-defined response, offering a seamless user experience directly in a familiar messaging environment.

✨ Features
WhatsApp Web Automation: Uses PyAutoGUI to control the browser interface, read incoming messages, and send replies.

Bilingual Support: Capable of understanding and responding to queries in both Arabic and English.

Intent Recognition: Implements an NLTK and TensorFlow model to classify user messages and identify their intent.

Custom Knowledge Base: Answers are sourced from a structured JSON file and an Excel sheet containing official Forsa program details.

Auto-trigger: Continuously monitors the chat for new messages and triggers responses automatically.

🛠️ Tech Stack
Automation: PyAutoGUI

Natural Language Processing (NLP): NLTK, TensorFlow, TFLearn

Data Handling: JSON, pandas (for Excel data)

Text Processing: arabic-reshaper, python-bidi (for correct Arabic text rendering)

Utilities: pyperclip, PIL (for screen color detection)

📁 Project Structure
text
forsa-whatsapp-bot/
├── main.py                 # Main application script
├── data.json               # Primary intents and responses dataset
├── forsa_data.xlsx         # Detailed Q&A about the Forsa program
├── colours_and_position.py # Utility for finding on-screen coordinates & colors
└── whatsapp/               # Directory containing UI element screenshots
    ├── ah.png
    ├── not.png
    └── X.png
🚀 Installation & Setup
Clone the repository:

bash
git clone https://github.com/your-username/forsa-whatsapp-bot.git
cd forsa-whatsapp-bot
Install required dependencies:

bash
pip install -r requirements.txt
Ensure you have the following ready:

Google Chrome or a similar browser.

A WhatsApp Web session logged in with your account.

The necessary UI element screenshots (ah.png, not.png, etc.) in the whatsapp/ folder.

📸 Usage
Run the main script:

bash
python main.py
The script will automatically open WhatsApp and position the browser window.

Navigate to the target chat in WhatsApp Web.

The bot will begin monitoring for new messages and automatically respond to recognized queries related to the Forsa program.

🧠 How It Works
Screen Monitoring: The script uses image recognition to locate the WhatsApp Web UI elements.

Message Capture: When a new message is detected (by checking for a specific UI color state), it is selected, copied to the clipboard, and processed.

Intent Classification: The user's message is passed to a pre-trained neural network model which classifies it into an intent tag (e.g., contact, forsa).

Response Generation: Based on the classified intent, a corresponding response is fetched from the knowledge base (data.json or forsa_data.xlsx).

Message Sending: The response is typed into the chat input field and sent automatically.

📄 License
This project is for educational and demonstrative purposes. Please use it responsibly and in accordance with WhatsApp's Terms of Service.

⚠️ Disclaimer
This project was developed in 2022 and is provided as-is. Automation of WhatsApp via unofficial methods may be against their terms of service. The user assumes all responsibility for how this software is used.
