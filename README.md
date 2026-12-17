# RecallCX — AI Customer Support That Remembers

**RecallCX** is an AI-powered customer support assistant that remembers previous customer interactions and uses those memories to provide personalized, context-aware support.

Unlike traditional AI chatbots that may treat every conversation as a new interaction, RecallCX uses **Hindsight** to retain and retrieve customer memories. It uses **Google Gemini** to generate responses based on the current conversation and relevant historical information.

Built for **Hack with Hyderabad 2026**.

---

## 1. Problem Statement

Traditional customer support chatbots often struggle to maintain continuity across conversations.

Customers may need to explain the same issue repeatedly, even when they have already contacted support about it.

This creates:
- Repetitive customer interactions.
- Poor customer experience.
- Loss of historical context.
- Difficulty tracking previously reported and resolved issues.

## 2. Our Solution

RecallCX introduces a memory-enabled customer support assistant.

It remembers relevant customer interactions, retrieves historical information when needed, and uses that context to generate personalized responses.

For example:

A customer previously reported that order `ORD-1042` was delayed. Support later confirmed that the issue was resolved.

When the same customer reports another delivery delay, RecallCX can:
1. Identify the previous interaction.
2. Recall the affected order.
3. Remember that the previous issue was resolved.
4. Recognize the new complaint as a separate issue.
5. Ask for the new order number instead of assuming the issue is already resolved.

## 3. Key Features

- **Persistent Customer Memory:** Stores customer interactions using Hindsight.
- **Context-Aware Responses:** Uses historical memories to personalize responses.
- **Memory Retrieval:** Retrieves relevant information based on customer ID and current queries.
- **Resolution Tracking:** Stores support-confirmed issue resolutions.
- **Customer History:** Retrieves previously stored customer interactions.
- **Customer Insights:** Generates summaries from historical customer information.
- **AI-Powered Conversations:** Uses Google Gemini to generate natural-language responses.

## 4. Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend | FastAPI |
| AI Model | Google Gemini API |
| Memory System | Hindsight |
| Frontend | HTML, CSS, JavaScript |
| API Testing | FastAPI Swagger UI |
| Version Control | Git and GitHub |

## 5. System Architecture

```text
             Customer
                |
                v
        RecallCX Web Interface
          (HTML, CSS, JS)
                |
                v
           FastAPI Backend
                |
                v
       Customer Support Logic
                |
          +-----+------+
          |            |
          v            v
     Hindsight      Google Gemini
   Memory System     API / LLM
          |            |
          v            |
   Retrieve Relevant   |
       Memories        |
          |            |
          +-----+------+
                |
                v
      Context-Aware Response
                |
                v
             Customer
```

### How It Works

**Step 1 — Customer Interaction**

The customer sends a message through the RecallCX web interface.

**Step 2 — Memory Retrieval**

The backend uses Hindsight to retrieve relevant memories associated with the customer.

**Step 3 — Context Preparation**

The retrieved memories are combined with the customer's current message.

**Step 4 — AI Response Generation**

Google Gemini uses the available context to generate a relevant response.

**Step 5 — Memory Retention**

New customer interactions and confirmed resolutions can be stored in Hindsight for future conversations.

## 6. Example Demonstration

We use synthetic customer data to demonstrate the memory capabilities.

### Previous Interaction

- Date: December 14, 2026
- Customer: Rahul
- Order ID: `ORD-1042`
- Issue: Delivery delay.

### Resolution

- Date: December 15, 2026
- Support confirmed that the delay issue was resolved.

### New Interaction

- Date: December 17, 2026
- Customer reports another delayed order: `ORD-2098`.

RecallCX retrieves the previous interaction and acknowledges the earlier resolution while treating the new complaint as a separate issue.

### Learning from New Interactions

The new order's resolution is also stored in Hindsight.

When Rahul later asks about his previous orders, RecallCX can recall both incidents and their respective resolutions.

This demonstrates how the assistant uses accumulated customer memories to improve continuity across interactions.

## 7. Project Structure

```text
RecallCX/
│
├── backend/
│   ├── main.py
│   ├── config.py
│   ├── models.py
│   └── hindsight_service.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## 8. Installation and Setup

### Prerequisites

- Python 3.10 or later.
- Git.
- Google Gemini API key.
- Hindsight API key and configured Hindsight bank.

### Step 1 — Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd RecallCX
```

### Step 2 — Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**

```powershell
venv\Scripts\activate
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

### Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Configure Environment Variables

Create a `.env` file in the project root and add the required credentials.

```env
GEMINI_API_KEY=your_gemini_api_key

HINDSIGHT_API_KEY=your_hindsight_api_key
HINDSIGHT_BASE_URL=your_hindsight_base_url
HINDSIGHT_BANK_PREFIX=your_hindsight_bank_id
```

Use your actual configuration variable names from `backend/config.py`.

**Important:** Never upload your `.env` file or expose API keys in a public repository.

### Step 5 — Run the Application

```bash
uvicorn backend.main:app --reload
```

Open the application in your browser:

```text
http://127.0.0.1:8000
```

FastAPI documentation:

```text
http://127.0.0.1:8000/docs
```

## 9. API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Serves the application |
| GET | `/health` | Checks backend connectivity |
| POST | `/chat` | Handles customer conversations |
| GET | `/history/{customer_id}` | Retrieves customer memories |
| GET | `/insights/{customer_id}` | Generates customer insights |
| POST | `/resolution` | Stores a confirmed resolution |
| POST | `/demo/seed` | Adds synthetic demo history |

## 10. Limitations

- The current demonstration uses synthetic customer data.
- It does not connect to live order-management or delivery-tracking systems.
- Delivery status and resolution information are based on stored demo interactions, not real-time logistics data.
- The quality of memory retrieval and generated responses depends on the available context and AI services.
- API access and internet connectivity are required for the external AI and memory services.

## 11. Future Improvements

- Integrate real order-management systems.
- Connect delivery tracking APIs.
- Support multiple customer profiles and authentication.
- Improve memory deduplication and relevance.
- Add sentiment analysis and escalation detection.
- Provide a support-agent dashboard.
- Add feedback-based memory refinement.

## 12. Team

**Project:** RecallCX  
**Event:** Hack with Hyderabad 2026

Built collaboratively by our team, covering AI logic, backend development, frontend development, design, integration, testing, and presentation.

## 13. Conclusion

RecallCX demonstrates how persistent memory can make AI-powered customer support more useful and context-aware.

By combining Hindsight's memory capabilities with Google Gemini's language generation, RecallCX aims to reduce repetitive interactions and provide more continuous customer support.

**RecallCX — Support that remembers.**