# Enterprise Document Q&A – RAG Assistant

## 📌 Project Overview

Enterprise Document Q&A is an AI-powered application that allows users to upload documents and ask questions based on their content. The system uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant information from uploaded documents and generate meaningful, context-based answers using a Large Language Model (LLM).

The application combines document processing, vector similarity search, and generative AI to make information retrieval easier, faster, and more efficient.

## 🎯 Objectives

- To develop an intelligent document question-answering system.
- To extract and process information from uploaded documents.
- To retrieve relevant content using vector similarity search.
- To generate context-aware answers using an LLM.
- To provide a simple and user-friendly web interface.

## ✨ Key Features

- **Document Upload:** Upload documents through a web interface.
- **Document Processing:** Extract and process text from uploaded documents.
- **Semantic Search:** Find relevant information using FAISS vector search.
- **AI-Powered Answers:** Generate answers using the Groq API.
- **RAG Architecture:** Combine information retrieval with generative AI.
- **Interactive Interface:** Ask questions and receive answers through a Flask web application.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Web application framework |
| FAISS | Vector similarity search |
| Groq API | AI-powered answer generation |
| RAG | Retrieval-Augmented Generation |
| HTML | Web page structure |
| CSS | User interface styling |
| JavaScript | Frontend interactions |

## ⚙️ System Architecture

The application follows a Retrieval-Augmented Generation workflow:

1. **Document Upload:** User uploads a document.
2. **Text Extraction:** Extract text from the uploaded document.
3. **Text Chunking:** Divide the extracted text into smaller chunks.
4. **Vector Embeddings:** Convert text chunks into vector representations.
5. **FAISS Indexing:** Store vectors for efficient similarity searching.
6. **Question Processing:** Accept a question from the user.
7. **Information Retrieval:** Retrieve relevant document chunks.
8. **Answer Generation:** Send the retrieved context and question to the Groq API.
9. **Response Display:** Display the generated answer to the user.

## 📂 Project Structure

```text
enterprise-doc-qa/
│
├── templates/
│   └── index.html
│
├── app.py
├── rag_engine.py
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

**Note:** The `.env` file contains API credentials and should never be uploaded to GitHub.

## 🚀 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/Meghamala-13/enterprise-doc-qa-rag.git
```

### Step 2: Navigate to the Project Folder

```bash
cd enterprise-doc-qa-rag
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure API Key

Create a `.env` file in the root directory and add:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace `your_groq_api_key` with your actual Groq API key.

### Step 7: Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## 🔐 Security

- API keys are stored in environment variables.
- The `.env` file is excluded using `.gitignore`.
- Virtual environment files are excluded from version control.

## 🔮 Future Enhancements

- Support for multiple document formats.
- Improved document retrieval accuracy.
- Conversation history and contextual memory.
- Multi-document question answering.
- Enhanced user interface and experience.

## 👩‍💻 Author

**Mallavarapu Meri Meghamala**

B.Tech – Computer Science and Engineering (AI & ML)

GitHub: [Meghamala-13](https://github.com/Meghamala-13)

## ⭐ Acknowledgment

This project helped me explore Retrieval-Augmented Generation, vector databases, Large Language Models, and AI-powered application development.

If you find this project useful, consider giving it a ⭐ on GitHub!