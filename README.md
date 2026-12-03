# 🎥 AI Meeting & Video Intelligence Assistant

An AI-powered application that transforms YouTube videos and local audio/video files into searchable, interactive knowledge. It automatically transcribes conversations, generates structured meeting insights, and enables users to ask questions about video content using Retrieval-Augmented Generation (RAG).

## 🚀 Overview

The **AI Meeting & Video Intelligence Assistant** is built using Python, Streamlit, LangChain, Whisper, Sarvam AI, Mistral AI, and ChromaDB.

Users can provide a YouTube URL or upload a local audio/video file. The application processes the audio, generates an English transcript (supporting both English and Hinglish input), and extracts meaningful insights such as:

- AI-generated video titles
- Concise bullet-point summaries
- Meeting action items
- Key decisions
- Open questions and follow-ups
- Interactive question-answering using RAG

Instead of manually watching lengthy recordings, users can quickly understand the content and interact with the transcript through an AI-powered chat interface.

## 📸 Application Preview

<p align="center">
  <img src="screenshots/dashboard.png" alt="AI Meeting and Video Intelligence Assistant Dashboard" width="100%">
</p>

## ✨ Features

### 1. Multiple Input Sources

- Process YouTube videos through their URLs.
- Upload local audio and video files.
- Download YouTube audio using `yt-dlp`.
- Convert audio into standardized 16 kHz mono WAV format.

### 2. Multilingual Speech-to-Text

- **English:** Local transcription using OpenAI Whisper.
- **Hinglish:** Sarvam AI's `saaras:v2.5` speech-to-text-translate API converts Hindi-English mixed speech into English text.
- Automatic audio chunking for handling longer recordings.

### 3. AI-Powered Content Analysis

Powered by Mistral AI (`mistral-small-latest`):

- Generate meaningful titles.
- Create structured bullet-point summaries.
- Extract actionable tasks, owners, and deadlines.
- Identify important meeting decisions.
- Highlight unresolved questions and follow-ups.

### 4. Map-Reduce Summarization

Handles lengthy transcripts by:

- Splitting transcripts into manageable chunks.
- Generating individual summaries for each chunk.
- Combining those summaries into a final coherent summary.

### 5. RAG-Based Video Chat

Ask questions directly about the processed video.

- Generate local embeddings using HuggingFace `all-MiniLM-L6-v2`.
- Store transcript embeddings in ChromaDB.
- Perform semantic similarity search.
- Retrieve the four most relevant transcript chunks.
- Generate context-grounded answers using Mistral AI.
- Instruct the model to acknowledge when information is unavailable in the transcript.

### 6. Interactive Interfaces

- Streamlit-based web application.
- Custom dark-themed interface.
- Terminal-based CLI application.
- Persistent session state for dashboard results and displayed chat history.

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit, Custom CSS |
| LLM | Mistral AI (`mistral-small-latest`) |
| Speech Recognition | OpenAI Whisper |
| Hinglish Transcription | Sarvam AI (`saaras:v2.5`) |
| LLM Framework | LangChain, LCEL |
| Embeddings | HuggingFace `all-MiniLM-L6-v2` |
| Vector Database | ChromaDB |
| Audio Processing | Pydub, FFmpeg |
| Video/Audio Download | yt-dlp |
| API Communication | Requests |

## 🏗️ System Architecture

```text
             USER INPUT
                  |
        +---------+---------+
        |                   |
    YouTube URL         Local File
        |                   |
      yt-dlp           Pydub/FFmpeg
        |                   |
        +---------+---------+
                  |
          Audio Processing
          16kHz Mono WAV
                  |
           Audio Chunking
           (10-minute chunks)
                  |
                  ▼
           TRANSCRIPTION
                  |
        +---------+---------+
        |                   |
      English             Hinglish
        |                   |
      Whisper            Sarvam AI
        |                   |
        +---------+---------+
                  |
          Full Transcript
                  |
        +---------+---------+
        |                   |
        ▼                   ▼
   MISTRAL AI            RAG PIPELINE
        |                   |
   +----+------+       Text Chunking
   |    |      |            |
 Title Summary Insights  Embeddings
        |                   |
        |                ChromaDB
        |                   |
        |             Similarity Search
        |              Top 4 Chunks
        |                   |
        |                Mistral AI
        |                   |
        |               Contextual Q&A
        |                   |
        +---------+---------+
                  |
             STREAMLIT UI
```

## 📂 Project Structure

```text
Video-AI-Assistant/
│
├── app.py                  # Streamlit web application
├── main.py                 # CLI application
├── requirements.txt        # Python dependencies
│
├── core/
│   ├── transcriber.py      # Whisper and Sarvam transcription
│   ├── summarizer.py       # Title generation and Map-Reduce
│   ├── extractor.py        # Action items and decision extraction
│   ├── vector_store.py     # Embeddings and ChromaDB
│   └── rag_engine.py       # RAG-based question answering
│
├── utils/
│   └── audio_processor.py  # Downloading, conversion and chunking
│
├── screenshots/
│   └── dashboard.png       # Application dashboard screenshot
│
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation & Setup

### Prerequisites

Make sure you have installed:

- Python 3.10 or later (use a version compatible with your dependencies).
- FFmpeg.
- Git.
- Mistral AI API key.
- Sarvam AI API key (required for Hinglish transcription).

### 1. Clone the Repository

```bash
git clone https://github.com/Anurag123731/Video-AI-Assistant.git

cd Video-AI-Assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**

```bash
.venv\Scripts\activate
```

**macOS/Linux:**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your API credentials using the variable names configured in your source code:

```env
MISTRAL_API_KEY=your_mistral_api_key
SARVAM_API_KEY=your_sarvam_api_key
```

**Important:** Verify the exact environment variable names in your application code before configuring them. Never commit your actual `.env` file or expose API credentials publicly.

### 5. Install FFmpeg

FFmpeg and FFprobe are required for audio extraction and conversion.

On Windows, download FFmpeg from:

https://www.gyan.dev/ffmpeg/builds/

Add the FFmpeg `bin` directory to your system PATH and verify:

```bash
ffmpeg -version
ffprobe -version
```

### 6. Run the Application

**Streamlit Web Interface:**

```bash
streamlit run app.py
```

**Command-Line Interface:**

```bash
python main.py
```

## 🔄 How the Application Works

1. **Input Processing:** The application accepts a YouTube URL or local audio/video file.
2. **Audio Extraction:** Audio is downloaded or converted into 16 kHz mono WAV format.
3. **Audio Chunking:** Long recordings are divided into 10-minute segments.
4. **Transcription:** Whisper handles English transcription, while Sarvam AI handles Hinglish transcription through smaller 25-second audio pieces.
5. **Content Analysis:** Mistral AI generates a title, summary, action items, key decisions, and open questions.
6. **Vector Indexing:** The transcript is divided into 1,000-character chunks with 200-character overlap and stored in ChromaDB using local embeddings.
7. **Interactive Q&A:** User questions trigger semantic retrieval of the four most relevant chunks, which are supplied to Mistral AI as context.

## 🧠 Key Technical Concepts

| Concept | Implementation |
|---|---|
| Speech-to-Text | Whisper and Sarvam AI |
| Map-Reduce | LangChain summarization pipeline |
| Embeddings | HuggingFace Sentence Transformers |
| Semantic Search | ChromaDB |
| Retrieval-Augmented Generation | Retriever + Mistral LLM |
| Prompt Chaining | LangChain Expression Language (LCEL) |
| Lazy Loading | Cached Whisper and embedding models |

## ⚠️ Current Limitations

- **No Speaker Diarization:** The application does not currently identify individual speakers.
- **Single-Video Vector Store:** Processing a new video replaces the existing transcript collection.
- **Limited Conversational Memory:** Chat history is displayed, but previous messages are not used for follow-up question retrieval.
- **Long Transcript Extraction:** Action items, decisions, and questions are extracted in a single LLM call rather than through Map-Reduce.
- **Local Storage:** Audio files and vector database data are stored locally.
- **API Dependencies:** Hinglish transcription and LLM analysis require external API access.

## 🔮 Future Improvements

- Add speaker diarization to identify individual speakers.
- Support multiple saved videos and persistent knowledge bases.
- Implement conversational memory for contextual follow-up questions.
- Add chunk-based extraction for very long recordings.
- Introduce PDF export for meeting summaries and action items.
- Add user authentication and cloud-based deployment.
- Implement progress tracking and improved error handling.

## 👨‍💻 Author

**Anurag Rawat**

B.Tech – Computer Science & Engineering (AI & ML)

GitHub: [@Anurag123731](https://github.com/Anurag123731)

---

⭐ If you find this project interesting, consider giving the repository a star!
