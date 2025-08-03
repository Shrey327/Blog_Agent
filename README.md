# Blog Agent

An AI-powered blog generation system built with LangGraph, FastAPI, and Groq LLM. This project automatically generates blog titles and content based on user-provided topics.

## Features

- 🤖 **AI-Powered Content Generation**: Uses Groq LLM for high-quality blog content
- 📝 **Two-Stage Generation**: Creates both titles and detailed content
- 🚀 **FastAPI Backend**: RESTful API for easy integration
- 🔄 **LangGraph Workflow**: Structured content generation pipeline
- 📊 **State Management**: Efficient state handling throughout the generation process

## Prerequisites

- Python 3.13+
- Groq API key

## Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd Blog_Agent
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   Create a `.env` file in the root directory:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   LANGSMITH_API_KEY=your_langsmith_api_key_here
   ```

## Usage

### Starting the Server

```bash
python app.py
```

The server will start on `http://localhost:8000`

### API Endpoints

#### POST /blogs
Generate a blog post based on a topic.

**Request:**
```bash
curl -X POST "http://localhost:8000/blogs" \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "Artificial Intelligence in Healthcare"
  }'
```

**Response:**
```json
{
  "data": {
    "topic": "Artificial Intelligence in Healthcare",
    "blog": {
      "title": "Generated Blog Title",
      "content": "Generated blog content..."
    }
  }
}
```

#### GET /blogs
Generate a blog post using query parameters.

**Request:**
```bash
curl "http://localhost:8000/blogs?topic=Machine%20Learning%20Basics"
```

## Project Structure

```
Blog_Agent/
├── app.py                 # FastAPI application
├── main.py               # Entry point
├── requirements.txt      # Python dependencies
├── pyproject.toml       # Project configuration
├── README.md            # This file
├── .env                 # Environment variables (create this)
└── src/
    ├── graphs/
    │   └── graph_builder.py    # LangGraph workflow builder
    ├── llms/
    │   └── groqllm.py         # Groq LLM integration
    ├── nodes/
    │   └── blog_node.py       # Blog generation nodes
    └── states/
        └── blogstate.py       # State management
```

## Development

### Running in Development Mode

```bash
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

### API Documentation

Once the server is running, visit:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## Configuration

### Environment Variables

- `GROQ_API_KEY`: Your Groq API key (required)
- `LANGSMITH_API_KEY`: LangSmith API key for tracing (optional)

### LangGraph Workflow

The blog generation follows this workflow:
1. **Topic Input**: User provides a topic
2. **Title Generation**: AI creates an SEO-friendly title
3. **Content Generation**: AI generates detailed blog content
4. **Output**: Returns both title and content

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- [LangGraph](https://github.com/langchain-ai/langgraph) for the workflow framework
- [FastAPI](https://fastapi.tiangolo.com/) for the web framework
- [Groq](https://groq.com/) for the LLM service
