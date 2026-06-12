# EduBridge Quick Start Guide

## 5-Minute Setup (Docker)

### Prerequisites
- Docker and Docker Compose installed
- Git installed

### Steps

```bash
# 1. Clone the project
git clone https://github.com/your-org/edubridge.git
cd EduBridge

# 2. Start everything
docker-compose up -d

# 3. Initialize database
docker-compose exec backend python manage.py migrate
docker-compose exec backend python manage.py createsuperuser

# 4. Access the system
# Frontend: http://localhost:3000
# Admin Panel: http://localhost:8000/admin
# API: http://localhost:8000/api/v1
```

## 10-Minute Setup (Local Development)

### Prerequisites
- Python 3.10+
- Node.js 18+
- PostgreSQL 14+

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your database settings

# Initialize database
python manage.py migrate
python manage.py createsuperuser

# Start backend
python manage.py runserver
```

Backend will be available at: `http://localhost:8000`

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Configure environment
cp .env.example .env

# Start development server
npm run dev
```

Frontend will be available at: `http://localhost:5173`

## First-Time Usage

### 1. Login to Admin Panel

```
URL: http://localhost:8000/admin
Username: Your superuser username
Password: Your superuser password
```

### 2. Create Grades and Subjects

```bash
docker-compose exec backend python manage.py shell
```

```python
from apps.resources.models import Grade, Subject

# Create grades
for num in [9, 10, 11, 12]:
    Grade.objects.get_or_create(grade_number=num)

# Create subjects
subjects = ['mathematics', 'physics', 'chemistry', 'biology', 'english']
for name in subjects:
    Subject.objects.get_or_create(name=name)

exit()
```

### 3. Access Student Portal

```
URL: http://localhost:3000
Features:
- Browse by grade and subject
- Search resources
- View resource details
- No login required
```

### 4. Register as Teacher

```
Click "Login" → "Create account"
Fill in:
- First and Last Name
- Email
- Username
- Password (min 8 chars)
- Phone
- School Name
```

### 5. Upload Resources (Teacher)

After login:
```
1. Click "My Dashboard"
2. Click "Upload New Resource"
3. Fill in the form:
   - Title: "Algebra Basics"
   - Description: Detailed description
   - Grade: Grade 9
   - Subject: Mathematics
   - Resource Type: Digital Textbook
   - File: Select PDF/DOC file
4. Click "Upload Resource"
```

### 6. Admin Approval

```
Admin Dashboard:
1. Go to http://localhost:8000/admin
2. Navigate to "Resources" section
3. Find uploaded resource
4. Check "is_approved" checkbox
5. Optionally check "is_featured"
6. Save
```

## Key URLs

| Page | URL | Access |
|------|-----|--------|
| Home | http://localhost:3000 | Public |
| Library | http://localhost:3000/library | Public |
| Login | http://localhost:3000/login | Public |
| Teacher Dashboard | http://localhost:3000/teacher/dashboard | Teachers only |
| Admin Dashboard | http://localhost:3000/admin/dashboard | Admins only |
| Admin Panel | http://localhost:8000/admin | Admins only |
| API Docs | http://localhost:8000/api/docs | Public |

## Default Credentials

After setup:
- **Admin**: Username/email and password you created
- **Teachers**: Create through registration form
- **Students**: No login required

## Common Commands

### Backend

```bash
# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Create sample data
python manage.py loaddata fixtures/initial_data.json

# Run tests
python manage.py test

# Shell access
python manage.py shell

# Collect static files
python manage.py collectstatic
```

### Frontend

```bash
# Install dependencies
npm install

# Development server
npm run dev

# Build for production
npm run build

# Run tests
npm test

# Run linter
npm run lint
```

### Docker

```bash
# Start all services
docker-compose up -d

# Stop services
docker-compose down

# View logs
docker-compose logs -f

# Run command in container
docker-compose exec backend python manage.py migrate

# Rebuild images
docker-compose build
```

## Troubleshooting

### Port Already in Use

```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# macOS/Linux
lsof -i :8000
kill -9 <PID>
```

### Database Connection Error

```bash
# Check PostgreSQL is running
psql -U postgres

# Verify DATABASE_URL in .env
# Format: postgresql://user:password@localhost:5432/db_name
```

### Node Modules Issues

```bash
rm -rf node_modules package-lock.json
npm install
```

### Permission Denied

```bash
# Linux
chmod +x manage.py
sudo chown -R $USER:$USER .
```

## Testing the API

### Get Grades

```bash
curl http://localhost:8000/api/v1/resources/grades/
```

### Get Resources

```bash
curl "http://localhost:8000/api/v1/resources/resources/?grade=1"
```

### Teacher Login

```bash
curl -X POST http://localhost:8000/api/v1/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"teacher1","password":"password123"}'
```

## File Locations

```
EduBridge/
├── backend/
│   ├── media/            # Uploaded resources
│   ├── logs/             # Application logs
│   └── staticfiles/      # Static files
├── frontend/
│   ├── dist/             # Built frontend
│   └── node_modules/     # Dependencies
└── docker/               # Container configs
```

## Environment Files

### Backend (.env)

```
DEBUG=False
SECRET_KEY=your-secret-key
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=postgresql://user:password@localhost:5432/edubridge
```

### Frontend (.env)

```
VITE_API_BASE_URL=http://localhost:8000/api/v1
VITE_API_TIMEOUT=30000
VITE_APP_ENVIRONMENT=development
```

## Next Steps

1. **Read Documentation**
   - See `docs/` folder for detailed guides
   - Read `IMPLEMENTATION_SUMMARY.md` for overview

2. **Upload Sample Resources**
   - Create 2-3 test resources as teacher
   - Approve them as admin
   - Test student viewing

3. **Test Offline**
   - Open DevTools (F12)
   - Go to Network tab
   - Refresh page to cache
   - Go offline (set connection to "Offline")
   - Verify cached resources still work

4. **Customize**
   - Update school name in settings
   - Upload school logo
   - Configure user roles
   - Set up email notifications

5. **Deploy**
   - See `docs/DEPLOYMENT.md` for production setup
   - Use Docker Compose for easiest deployment
   - Consider cloud options for scaling

## Performance Tips

- Use Chrome/Edge browsers for best performance
- Clear cache if pages seem outdated
- For slow connections, limit resource size
- Use cloud deployment for multiple schools

## Security Reminders

- Change SECRET_KEY in production
- Use strong passwords for superuser
- Keep Django and dependencies updated
- Enable HTTPS in production
- Use environment variables for secrets
- Regular backups of database and files

## Support

- Documentation: `docs/` folder
- GitHub Issues: For bug reports
- GitHub Discussions: For questions
- Email: support@edubridge.edu.et

## What Works Now (MVP)

✅ Student browsing and searching
✅ Teacher registration and login
✅ Resource upload and management
✅ Admin dashboard and statistics
✅ Offline access preparation
✅ Mobile responsive design
✅ API with proper authentication
✅ Database with all models

## Ready for Production?

The system is ready for:
- Local school deployment
- Testing with real users
- Pilot program launch
- Multi-school rollout (with Docker)

Recommended next steps:
1. Test with actual teachers and students
2. Get feedback and iterate
3. Implement Phase 2 features (forums, quizzes)
4. Plan multi-school deployment

---

**You're all set! Start with Docker if you're new, or local development if you want to customize the code.**
