# AI Travel & Policy Assistant

An AI-powered enterprise travel assistant designed to help employees understand company travel policies, check travel eligibility, validate business trips, and calculate reimbursement amounts.

The application combines **Retrieval-Augmented Generation (RAG)** with rule-based validation tools to provide policy-aware travel assistance through an interactive web dashboard.

## Project Overview

Employees often need to refer to multiple company policy documents to understand travel limits, airport transportation rules, approval requirements, and reimbursement guidelines.

This project simplifies that process by providing a centralized AI assistant that can answer travel-related questions using company policy documents and dedicated Python validation tools.

The application also includes an administrative dashboard for accessing travel assistance and managing travel-related information.

## Key Features

### 1. AI Travel Assistant
- Answers employee questions about company travel policies.
- Supports conversational interactions and follow-up questions.
- Retrieves relevant information from company policy documents.
- Uses Gemini to generate context-aware responses.
- Handles general greetings and travel-related conversations.

### 2. Retrieval-Augmented Generation (RAG)
- Loads company policy documents from the policy directory.
- Splits documents into smaller text chunks.
- Generates vector embeddings using Sentence Transformers.
- Uses FAISS for similarity-based document retrieval.
- Provides retrieved policy context to the Gemini model.
- Reduces unsupported answers by grounding responses in available policy documents.

### 3. Employee Eligibility Checking
Checks employee eligibility using predefined employee records.

| Employee ID | Eligibility Status |
|---|---|
| EMP001 | Eligible |
| EMP002 | Approval Required |
| EMP004 | Not Eligible |
| EMP999 | Unknown |

### 4. Trip Validation
Validates business travel requests using available company travel rules.

Examples include:
- Checking travel costs against country-specific limits.
- Validating business travel expenses.
- Identifying trips that may require additional approval.

### 5. Reimbursement Calculation
Uses a dedicated Python reimbursement module to calculate reimbursement amounts based on the implemented rules.

### 6. Enterprise Admin Dashboard
The Flask-based dashboard provides sections for:

- Overview
- Employee Management
- Travel Requests
- Reimbursements
- Policy Management
- AI Assistant
- Analytics and Reports
- Settings and System Status

Some dashboard information may be demo data or depend on database integration.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend | Flask |
| Frontend | HTML, CSS, JavaScript |
| Large Language Model | Google Gemini |
| Embedding Model | Sentence Transformers |
| Vector Database | FAISS |
| Database | SQLite |
| Environment Management | Python Virtual Environment |
| Configuration | Python dotenv |

## Project Structure

```text
uber-ai-travel-policy-assistant/
│
├── app/
│   ├── app.py
│   ├── routes/
│   │   └── dashboard.py
│   ├── static/
│   │   └── css/
│   │       └── style.css
│   └── templates/
│       ├── base.html
│       └── dashboard.html
│
├── data/
│   └── company_policy/
│       ├── airport_policy.txt
│       ├── approval_policy.txt
│       ├── cancellation_policy.txt
│       ├── employee_eligibility.txt
│       ├── expense_policy.txt
│       ├── travel_policy_india.txt
│       └── travel_policy_us.txt
│
├── src/
│   ├── agent.py
│   ├── assistance.py
│   ├── chunking.py
│   ├── context_resolver.py
│   ├── database.py
│   ├── eligibility_tool.py
│   ├── embeddings.py
│   ├── ingestion.py
│   ├── manual.py
│   ├── memory.py
│   ├── prompt.py
│   ├── rag.py
│   ├── reimbursement.py
│   ├── retrieval.py
│   ├── router.py
│   ├── trip_validator.py
│   └── vectore_store.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd uber-ai-travel-policy-assistant
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
```

Activate it:

**Linux / macOS**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Replace the placeholder with your actual Gemini API key.

**Important:** Never upload your API key or `.env` file to GitHub.

### 5. Run the Application

From the project root, run:

```bash
python -m app.app
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

## How the RAG Pipeline Works

The application follows a Retrieval-Augmented Generation workflow.

```text
Company Policy Documents
          |
          v
    Document Ingestion
          |
          v
     Text Chunking
          |
          v
  Generate Embeddings
          |
          v
      FAISS Index
          |
          v
   User Question
          |
          v
  Retrieve Relevant Chunks
          |
          v
  Gemini LLM + Context
          |
          v
    Final Response
```

The retrieval process provides relevant company policy information to the language model before it generates an answer.

## How the Assistant Processes Questions

The assistant uses a routing mechanism to identify the type of user request.

```text
            User Question
                  |
                  v
            Question Router
                  |
       +----------+-----------+
       |          |           |
       v          v           v
  Eligibility  Reimbursement  Trip Validation
       |          |           |
       v          v           v
  Employee     Calculate     Validate
  Records      Amount        Trip
       |          |           |
       +----------+-----------+
                  |
                  v
          General Policy Query
                  |
                  v
              RAG Pipeline
                  |
                  v
           Assistant Response
```

## Example Questions

Users can interact with the assistant using natural language.

**Travel Policy**
- What is the standard airport travel limit in India?
- What is the travel expense limit in the USA?
- What happens if I exceed the allowed travel limit?

**Employee Eligibility**
- Is EMP001 eligible for company travel?
- Check the eligibility of EMP002.
- Can EMP004 use the company travel program?

**Trip Validation**
- Can I book a business ride in India costing INR 1,500?
- My airport ride costs INR 2,500. Does it require approval?
- Can I book a USA business trip costing USD 90?

**Reimbursement**
- Calculate reimbursement for INR 1,500 in India.
- How much reimbursement can I claim for my business trip?

## Future Enhancements

- Database-backed employee management.
- Complete travel request lifecycle management.
- Manager approval workflows.
- Reimbursement claim tracking and payment status.
- Advanced analytics and reporting.
- Secure administrator authentication and role-based access.
- Session-based conversation memory for multiple users.
- More advanced trip validation using travel purpose, time, location, and approval status.

## Important Notes

- Policy answers depend on the information available in the company policy documents.
- Employee eligibility currently uses predefined records in the Python eligibility module.
- A trip marked as requiring approval must not be treated as automatically approved.
- Reimbursement calculation does not necessarily mean that a claim has been approved or paid.
- This project is intended as an enterprise travel assistance prototype and requires further security and workflow enhancements before production deployment.


