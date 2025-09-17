# AI-Powered Excel Mock Interviewer

An intelligent system for conducting automated Excel skill assessments using AI. This system provides structured interviews, intelligent answer evaluation, and comprehensive feedback reports.

## 🚀 Features

- **Structured Interview Flow**: Multi-turn conversation simulating real interviews
- **Intelligent Evaluation**: AI-powered assessment of Excel knowledge and skills
- **Adaptive Questioning**: Dynamic difficulty adjustment based on performance
- **Comprehensive Feedback**: Detailed performance reports with actionable insights
- **Modern Web Interface**: Responsive React frontend with real-time updates
- **Scalable Architecture**: FastAPI backend with PostgreSQL and Redis

## 🏗️ Architecture

### Backend (FastAPI + Python)
- **API Layer**: RESTful endpoints for interview management
- **AI Services**: OpenAI integration for question generation and evaluation
- **Question Bank**: Comprehensive Excel question database
- **State Management**: Session tracking and interview flow control
- **Database**: PostgreSQL for persistent storage, Redis for caching

### Frontend (React + TypeScript)
- **Interview Setup**: Candidate registration and session initialization
- **Interview Interface**: Real-time question presentation and response submission
- **Results Dashboard**: Comprehensive performance reports and feedback
- **State Management**: Zustand for application state
- **UI/UX**: Tailwind CSS with responsive design

## 📋 Prerequisites

- Python 3.11+
- Node.js 18+
- Docker & Docker Compose (optional)
- OpenAI API Key

## 🛠️ Installation

### Option 1: Docker Compose (Recommended)

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd AI-Interviewer
   ```

2. **Set up environment variables**
   ```bash
   cp env.example .env
   # Edit .env and add your OpenAI API key
   ```

3. **Start the services**
   ```bash
   docker-compose up -d
   ```

4. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

### Option 2: Manual Setup

#### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp ../env.example .env
   # Edit .env with your configuration
   ```

5. **Start the backend**
   ```bash
   uvicorn app.main:app --reload
   ```

#### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start the development server**
   ```bash
   npm run dev
   ```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the root directory:

```env
# Database Configuration
DATABASE_URL=postgresql://username:password@localhost:5432/excel_interviewer
REDIS_URL=redis://localhost:6379

# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Application Configuration
SECRET_KEY=your_secret_key_here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Environment
ENVIRONMENT=development
DEBUG=True

# Frontend Configuration
VITE_API_BASE_URL=http://localhost:8000
```

## 📊 Question Categories

The system includes questions across five main categories:

1. **Basic Operations** (20%)
   - Cell references, formatting, basic formulas
   - Data entry and manipulation

2. **Formulas & Functions** (30%)
   - VLOOKUP, INDEX/MATCH, array formulas
   - Statistical and mathematical functions

3. **Data Analysis** (25%)
   - Pivot tables, data visualization
   - Trend analysis and insights

4. **Advanced Features** (15%)
   - Power Query, Power Pivot, DAX
   - Automation and macros

5. **Scenario-based** (10%)
   - Real-world business problems
   - Complex data modeling

## 🎯 Evaluation Criteria

Each response is evaluated on four dimensions:

- **Technical Accuracy** (40%): Correctness of Excel concepts and methods
- **Problem-solving Approach** (25%): Logical thinking and methodology
- **Efficiency & Best Practices** (20%): Optimal solutions and best practices
- **Communication Clarity** (15%): Clear explanation and articulation

## 📈 API Endpoints

### Interview Management
- `POST /api/v1/interview/sessions` - Create new interview session
- `POST /api/v1/interview/sessions/{id}/start` - Start interview
- `GET /api/v1/interview/sessions/{id}/next-question` - Get next question
- `POST /api/v1/interview/sessions/{id}/responses` - Submit response
- `POST /api/v1/interview/sessions/{id}/complete` - Complete interview
- `GET /api/v1/interview/sessions/{id}/status` - Get session status
- `GET /api/v1/interview/sessions/{id}/report` - Get final report

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest tests/
```

### Frontend Tests
```bash
cd frontend
npm test
```

## 🚀 Deployment

### Production Deployment

1. **Build production images**
   ```bash
   docker-compose -f docker-compose.prod.yml build
   ```

2. **Deploy to production**
   ```bash
   docker-compose -f docker-compose.prod.yml up -d
   ```

### Environment-specific Configuration

- **Development**: Hot reloading, debug mode enabled
- **Production**: Optimized builds, security hardening
- **Staging**: Production-like environment for testing

## 📝 Sample Interview Flow

1. **Setup**: Candidate enters name and email
2. **Introduction**: AI interviewer introduces itself and explains the process
3. **Question Rounds**: 5-8 questions with adaptive difficulty
4. **Real-time Evaluation**: Each response is evaluated immediately
5. **Final Report**: Comprehensive feedback with scores and recommendations

## 🔍 Monitoring & Analytics

- **Performance Metrics**: Response times, success rates
- **Usage Analytics**: Question difficulty distribution, completion rates
- **Error Tracking**: API errors, frontend issues
- **User Feedback**: Interview experience ratings

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

For support and questions:
- Create an issue in the repository
- Contact the development team
- Check the documentation at `/docs` endpoint

## 🔮 Future Enhancements

- **Multi-language Support**: Interviews in different languages
- **Video Integration**: Face-to-face interview capabilities
- **Advanced Analytics**: Machine learning insights
- **Integration APIs**: ATS and HR system connections
- **Mobile App**: Native mobile application
- **Custom Question Banks**: Industry-specific questions

---

**Built with ❤️ for modern hiring processes**
