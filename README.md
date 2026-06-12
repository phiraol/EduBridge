# EduBridge: Digital Learning Resource Platform

A complete, production-ready learning resource platform designed for rural high schools in Ethiopia, with offline capabilities and low hardware requirements.

## 🎯 Project Overview

EduBridge solves the critical problem of limited access to textbooks and learning materials in rural schools. The system enables:

- **Students**: Access digital textbooks and learning materials without registration
- **Teachers**: Upload and manage educational resources
- **Admins**: Monitor resources and manage the platform
- **Offline Mode**: Full functionality without internet connectivity
- **Low Bandwidth**: Optimized for slow connections and limited data

## 🏗️ System Architecture

### Tech Stack

**Backend:**
- Django 4.2+ with Django REST Framework
- PostgreSQL 14+
- Python 3.10+

**Frontend:**
- React 18+
- Vite for build tooling
- Tailwind CSS for styling
- PWA for offline support
- pdfjs-dist for PDF rendering

**Infrastructure:**
- Docker & Docker Compose for containerization
- Nginx for reverse proxy
- Optional: AWS S3 for file storage

## 📋 Quick Start

### Prerequisites
- Python 3.10+
- Node.js 18+
- PostgreSQL 14+
- Docker & Docker Compose (optional)

### Installation

#### Option 1: Local Development

```bash
# Clone the repository
git clone https://github.com/your-org/edubridge.git
cd EduBridge

# Backend setup
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver

# Frontend setup (in new terminal)
cd frontend
npm install
npm run dev
```

#### Option 2: Docker Deployment

```bash
docker-compose up -d
```

Access:
- Frontend: http://localhost:3000
- Admin: http://localhost:8000/admin
- API: http://localhost:8000/api

## 🗄️ Database Schema

### Core Tables

**Users**
- id, email, password_hash, role (teacher/admin), created_at

**Teachers**
- id, user_id, school_name, subjects, created_at

**Grades**
- id, grade_number (9, 10, 11, 12)

**Subjects**
- id, name (Mathematics, Physics, Chemistry, Biology, English, etc.)

**Resources**
- id, title, description, file_path, resource_type, grade_id, subject_id, uploaded_by, created_at

**Resource Types**
- textbook, notes, exam, exercise

## 🔐 Security Features

- ✅ Secure password hashing (PBKDF2)
- ✅ JWT authentication for teachers
- ✅ CSRF protection
- ✅ SQL injection prevention
- ✅ File upload validation
- ✅ Role-based access control
- ✅ Secure file serving

## 📱 Features

### MVP (Version 1)

**Student Features:**
- Browse digital textbooks by grade and subject
- Search and filter resources
- View PDFs with zoom and download
- Offline access to downloaded materials
- Responsive mobile interface

**Teacher Features:**
- Secure login
- Upload textbooks, notes, exams, exercises
- Organize by grade and subject
- Edit and delete resources
- Dashboard with upload history

**Admin Features:**
- Manage teacher accounts
- Monitor resource uploads
- System analytics
- School information management

### Future Features

**Phase 2:**
- Past exam library
- Teacher notes section
- Practice quizzes
- Discussion forums
- System announcements

**Phase 3:**
- SMS-based learning support
- Student progress tracking
- Advanced analytics
- Multi-school support

## 📦 Deployment

### Local School Deployment
```bash
# Run on school server
docker-compose -f docker-compose.local.yml up -d
```

### Cloud Deployment
```bash
# Deploy to AWS/Azure/GCP
./scripts/deploy.sh production
```

## 📚 Documentation

- [Installation Guide](docs/INSTALLATION.md)
- [User Guide](docs/USER_GUIDE.md)
- [API Documentation](docs/API_DOCUMENTATION.md)
- [Deployment Guide](docs/DEPLOYMENT.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Database Schema](docs/DATABASE_SCHEMA.md)

## 🧪 Testing

```bash
# Backend tests
cd backend
python manage.py test

# Frontend tests
cd frontend
npm test

# Run all tests
npm run test:all
```

## 🚀 Development

```bash
# Backend development server
cd backend
python manage.py runserver

# Frontend development server
cd frontend
npm run dev

# Build for production
npm run build
```

## 📊 Project Status

- [x] Project structure
- [x] Database design
- [ ] Backend API implementation
- [ ] Frontend development
- [ ] Testing
- [ ] Documentation
- [ ] Deployment

## 🤝 Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

## 📄 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

## ✉️ Contact

For questions or support, please contact: support@edubridge.edu.et

## 🙏 Acknowledgments

- Rural Education Initiative
- Wollega Zone Schools
- Ethiopian Ministry of Education

---

**Built with ❤️ for rural education in Ethiopia**
