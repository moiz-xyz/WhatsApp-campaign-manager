# 📱 WAHA WhatsApp Campaign Manager

A **Streamlit-based bulk WhatsApp campaign manager** built on top of **WAHA (WhatsApp HTTP API)**.  
This application helps businesses send **personalized WhatsApp messages in bulk** while maintaining safe sending limits.

---

## 🚀 Features

- 📂 Upload contacts via **CSV, Excel (XLSX), or TXT** files
- 🧠 Message personalization using `{name}` placeholder
- 🕒 Adjustable **anti-ban delay** between messages
- 📊 Real-time progress and status logs
- ✅ WhatsApp number existence check before sending
- 🔐 Secure API handling using environment variables
- 🇵🇰 Automatic Pakistani number formatting (`03xx → 92xxx`)

---

## 🛠 Tech Stack

- Python
- Streamlit
- Pandas
- Requests
- python-dotenv
- WAHA WhatsApp API

---

## 📁 Project Structure

```
├── app.py
├── .env
├── requirements.txt
└── README.md
```

---

## ⚙️ Environment Variables

Create a `.env` file in the root directory:

```
BASE_URL= your_waha_url_here
API_KEY=your_waha_api_key_here
```

> ⚠️ Ensure your WAHA server is running and logged in before starting the app.

---

## ▶️ How to Run the App

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Start the Streamlit application:
```bash
streamlit run app.py
```

3. Open in browser:
```
http://localhost:8501
```

---

## 📂 Supported Contact Files

### CSV / Excel Format

Must contain at least **one phone number column**.  
Optional **name column** for personalization.

Example:

| Phone Number | Name |
|-------------|------|
| 03012345678 | Ali |
| 03123456789 | Ahmed |

---

### TXT Format

One phone number per line:
```
03012345678
03123456789
03219876543
```

---

## ✉️ Message Personalization

Use `{name}` inside your message template:

```
Assalam-o-Alaikum {name},
Apni battery shop ka WhatsApp aur sales ek CRM se manage karein.
```

If no name column is selected, personalization is skipped automatically.

---

## 🧠 How the App Works

1. Upload contact file
2. Select phone number column
3. (Optional) Select name column
4. Write message template
5. Set delay (recommended **10+ seconds**)
6. Enter WAHA session ID
7. Start bulk campaign

The system:
- Cleans phone numbers
- Checks WhatsApp availability
- Sends messages sequentially
- Shows real-time progress

---

## ⚠️ Anti-Ban Best Practices

- Keep delay **above 5 seconds**
- Avoid spammy or misleading content
- Warm up WhatsApp numbers before large campaigns

---

## 📊 Campaign Summary Output

After completion, the app displays:
- ✅ Total messages sent
- ❌ Total failed messages
- Live logs for each contact

---

## 🔐 Disclaimer

This project is intended for **educational and business automation purposes only**.  
Users are responsible for complying with **WhatsApp policies and local laws**.

---

## 👤 Author

**Moiz**  
WhatsApp Automation & CRM Solutions  
Built using Python and Streamlit
