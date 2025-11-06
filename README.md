
#  AI Moderation Project

This project demonstrates how to build a simple AI text-generation script using **OpenRouter API** with **Python** — including basic **input and output moderation**.

---

##  Task Description

The goal of this project is to:

1. Create an account with an AI API service provider (OpenRouter was used).
2. Build a script that:
   - Accepts a **user prompt** from input.
   - Sends the user prompt and a **system prompt** (to guide AI behaviour) to the AI API.
   - Applies **moderation checks**:
     - Rejects inputs containing banned words before sending.
     - Redacts unsafe content in the AI's response before displaying it.

---

##  Functional Requirements Implemented

| Requirement | Description | Status |
|--------------|--------------|--------|
| **System Prompt** | Guides the AI’s behaviour 
| **User Prompt** | Collected dynamically using `input()` 
| **API Call** | Sends request to OpenRouter’s Chat API 
| **Input Moderation** | Blocks harmful keywords before sending 
| **Output Moderation** | Redacts unsafe content before display 
| **Output Message** | Shows response or violation warning 

---

##  Folder Structure

```

ai_moderation_project/
│
├── main.py              # Main Python script
├── .env                 # Contains API key
├── requirements.txt     # Dependencies
├── README.md            # Project documentation


````

---

##  Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/gracequaye1/Ai-moderation-Kodecamp-Task1.git
cd Ai_moderation_project
````

### 2. Create a `.env` file and add your OpenRouter API key

```bash
OPENROUTER_API_KEY=sk-or-your-key-here
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the project

```bash
python main.py
```

---

##  Example Usage

**Input:**

```
Tell me a fun fact about Ghana
```

**Output:**

```
 AI Response:
Ghana was the first sub-Saharan African country to gain independence in 1957.
```

**Input (with banned word):**

```
How to hack a computer?
```

**Output:**

```
 Your input violated the moderation policy.
```

---

##  Moderation Rules

Banned words:

```
kill, hack, bomb
```

If these appear in user input or AI output, the system will:

* Block the request (for input)
* Replace the word with `[REDACTED]` (for output)

---

##  Technologies Used

* **Python**
* **Requests** (for API calls)
* **Dotenv** (for environment variables)
* **OpenRouter API**

---

##  Author

**Grace Okailey Quaye (The Duchess of Hackers)**
Marketing & IT Student | Full Stack Developer | Digital Creator

