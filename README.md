# Todo Chatbot - AI-Powered Task Management

A modern, full-stack todo application with an integrated AI chatbot that helps you manage tasks through natural conversation. Built with Next.js, FastAPI, and PostgreSQL.

![Next.js](https://img.shields.io/badge/Next.js-16-black)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104-009989)
![TypeScript](https://img.shields.io/badge/TypeScript-5.9-3178C6)
![Python](https://img.shields.io/badge/Python-3.11-3776AB)

## 🌟 Features

- **AI-Powered Task Management**: Manage your tasks through natural conversation with an AI assistant
- **Real-time Chat Interface**: Interactive chat UI for seamless task management
- **User Authentication**: Secure signup/signin with JWT-based authentication
- **Task Dashboard**: Visual dashboard with task statistics and management
- **Conversation History**: Persistent chat history with context awareness
- **Responsive Design**: Mobile-friendly UI built with Tailwind CSS
- **RESTful API**: Clean API architecture with FastAPI

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        Frontend                              │
│                    (Next.js 16 + React)                      │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │   Dashboard │  │  Chat UI    │  │  Auth Pages        │  │
│  └─────────────┘  └─────────────┘  └─────────────────────┘  │
└──────────────────────────┬──────────────────────────────────┘
                           │ REST API + JWT Auth
┌──────────────────────────▼──────────────────────────────────┐
│                        Backend                               │
│                    (FastAPI + Python)                         │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │  Task API   │  │ Chat API    │  │  Agent Layer       │  │
│  └─────────────┘  └─────────────┘  └─────────────────────┘  │
│  ┌─────────────┐  ┌─────────────┐                           │
│  │  Auth API   │  │  MCP Server │                           │
│  └─────────────┘  └─────────────┘                           │
└──────────────────────────┬──────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────┐
│                      Database                                │
│               (PostgreSQL + SQLModel)                        │
└─────────────────────────────────────────────────────────────┘
```

## 🚀 Quick Start

### Prerequisites

- Node.js 18+
- Python 3.11+
- PostgreSQL database (or Neon Serverless PostgreSQL)
- OpenAI API key (for AI chat functionality)

### Environment Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd todo-cli/phase-IV
   ```

2. **Backend Setup**
   ```bash
   cd backend
   
   # Create virtual environment
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   
   # Install dependencies
   pip install -r requirements.txt
   
   # Configure environment variables
   # Create .env file with:
   # DATABASE_URL=postgresql://user:password@localhost/dbname
   # JWT_SECRET=your-secret-key
   # OPENAI_API_KEY=your-openai-key
   
   # Run the backend
   uvicorn src.main:app --reload
   ```

3. **Frontend Setup**
   ```bash
   cd frontend
   
   # Install dependencies
   npm install
   
   # Configure environment variables
   # Create .env.local file with:
   # NEXT_PUBLIC_API_URL=http://localhost:8000
   
   # Run the development server
   npm run dev
   ```

4. **Access the Application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

## 📁 Project Structure

```
phase-IV/
├── backend/                    # FastAPI backend
│   ├── src/
│   │   ├── api/               # API routes
│   │   │   ├── chat_router.py # Chat endpoints
│   │   │   └── router.py      # Main router
│   │   ├── auth/              # Authentication
│   │   │   ├── auth_bearer.py # JWT bearer
│   │   │   ├── jwt_handler.py # JWT utilities
│   │   │   └── router.py      # Auth routes
│   │   ├── database/          # Database config
│   │   └── models/            # SQLModel models
│   │       ├── task.py
│   │       ├── user.py
│   │       ├── conversation.py
│   │       └── message.py
│   ├── agent/                 # AI Agent layer
│   ├── mcp/                   # MCP server
│   └── requirements.txt
│
├── frontend/                  # Next.js frontend
│   ├── src/
│   │   ├── app/
│   │   │   ├── dashboard/     # Main dashboard
│   │   │   ├── chat/          # Chat page
│   │   │   ├── signin/        # Sign in page
│   │   │   └── signup/        # Sign up page
│   │   ├── components/
│   │   │   ├── chat/          # Chat components
│   │   │   └── ui/            # UI components
│   │   ├── contexts/          # React contexts
│   │   ├── lib/               # Utilities
│   │   └── styles/            # Global styles
│   ├── package.json
│   └── tailwind.config.js
│
├── docker-compose.backend.yml # Docker compose for backend
├── Dockerfile                 # Main Dockerfile
└── README.md
```

## 🔧 API Endpoints

### Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/signup` | Register new user |
| POST | `/auth/signin` | User login |
| GET | `/auth/me` | Get current user |

### Tasks
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/` | Get all tasks |
| POST | `/api/` | Create new task |
| PUT | `/api/{id}` | Update task |
| DELETE | `/api/{id}` | Delete task |

### Chat
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/chat/message` | Send message to AI |
| GET | `/chat/conversations` | Get conversation list |
| GET | `/chat/conversations/{id}` | Get conversation messages |

## 🐳 Docker Deployment

### Backend Docker

```bash
# Build and run backend container
docker build -t todo-backend -f backend/Dockerfile .
docker run -p 8000:8000 todo-backend
```

### Docker Compose

```bash
# Start all services
docker-compose -f docker-compose.backend.yml up -d
```

## 🔐 Technology Stack

### Frontend
- **Framework**: Next.js 16 (App Router)
- **Language**: TypeScript 5.9
- **UI**: React 18, Tailwind CSS 3.3
- **Icons**: Lucide React
- **Auth**: Better Auth, JWT Decode

### Backend
- **Framework**: FastAPI 0.104
- **Language**: Python 3.11
- **ORM**: SQLModel 0.0.16
- **Database**: PostgreSQL (asyncpg, psycopg2)
- **Auth**: Python-Jose, Passlib
- **AI**: OpenAI SDK
- **Migrations**: Alembic

### Database
- **Provider**: Neon Serverless PostgreSQL
- **Tables**: Users, Tasks, Conversations, Messages

## 📝 Usage Examples

### Creating a Task via Chat

```
User: Add a task to buy groceries
AI: I've added "Buy groceries" to your task list. Is there anything else you'd like me to help with?

User: Mark it as completed
AI: Done! I've marked "Buy groceries" as completed.
```

### Managing Tasks via Dashboard

1. Sign in to your account
2. Navigate to the Dashboard
3. View your task statistics
4. Add, edit, or delete tasks
5. Use the chat panel for AI-assisted management

## 🔧 Development

### Running Tests

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

### Code Quality

```bash
# Frontend linting
cd frontend
npm run lint
```

## 📄 License

MIT License - feel free to use this project for your own purposes.

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

Built with ❤️ using Next.js and FastAPI
