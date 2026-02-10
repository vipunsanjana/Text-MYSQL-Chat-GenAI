# 📄 README.md

```md
# 🚀 Text-to-SQL AI API

An AI-powered FastAPI backend that converts natural language questions into SQL queries, executes them on a database, and returns both SQL results and human-readable answers.

---

## 📌 Project Overview

This project allows users to:

✅ Ask questions in natural language  
✅ Automatically generate SQL queries using LLM (Gemini / HuggingFace)  
✅ Execute queries on MySQL database  
✅ Convert SQL results into natural language answers  

---

## 🛠 Tech Stack

- **Backend:** FastAPI  
- **Language:** Python  
- **LLM Integration:**  
  - Google Gemini (GenAI)  
  - HuggingFace (Optional)  
- **Database:** MySQL  
- **AI Framework:** LangChain  
- **Environment Management:** Python venv  

---

## 📂 Project Structure

```

app/
│
├── db/
│   └── db_func.py
│
├── routes/
│   └── sql_routes.py
│   └── text_to_sql.py
│
├── services/
│   └── llm.py
│
├── utils/
│   └── config.py
│   └── logger.py
│
├── model/
│   └── model.py
│
└── main.py

````

---

## ⚙️ Installation

### 1️⃣ Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME
````

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

Activate:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / Mac**

```bash
source venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Environment Variables

Create `.env`

```
GEMINI_API_KEY=your_api_key_here
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=your_database
```

---

## ▶️ Running the Server

```bash
uvicorn app.main:app --reload
```

API runs at:

```
http://127.0.0.1:8001
```

---

## 📡 API Endpoints

### 🔹 Health Check

```
GET /sql/
```

---

### 🔹 Convert Question → SQL → Answer

```
POST /sql/convertQuestionToText
```

Request:

```json
{
  "question": "Show first 5 orders"
}
```

---

### 🔹 Run Direct SQL Query

```
POST /sql/getqueryresult
```

Request:

```json
{
  "query": "SELECT * FROM Orders LIMIT 5"
}
```

---

## 🤖 LLM Support

| Provider    | Model                  |
| ----------- | ---------------------- |
| Google      | Gemini 3 Flash Preview |
| HuggingFace | Qwen2.5 VL 7B Instruct |

---

## 🔒 Security Notes

⚠ Never commit:

* `.env`
* API Keys
* Database credentials
* venv folder

---

## 👨‍💻 Author

**Name:** Vipun Sanjana(Software Engineer)
**GitHub:** [https://github.com/vipunsanjana](https://github.com/vipunsanjana)
**Email:** vipunsanjana34@gmail.com

---

## ⭐ Support

If you like this project:

⭐ Star the repo
🍴 Fork it
🧠 Contribute
