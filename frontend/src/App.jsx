import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom'
import { useAuth } from './hooks/useAuth'
import Layout from './components/common/Layout'
import ProtectedRoute from './components/auth/ProtectedRoute'

// Pages - Student
import StudentHome from './pages/StudentHome'
import StudentLibrary from './pages/StudentLibrary'
import StudentReader from './pages/StudentReader'

// Pages - Teacher
import TeacherDashboard from './pages/TeacherDashboard'

// Pages - Admin
import AdminDashboard from './pages/AdminDashboard'

// Pages - Auth
import LoginPage from './pages/LoginPage'
import NotFound from './pages/NotFound'

export default function App() {
    const { user, isLoading } = useAuth()

    if (isLoading) {
        return (
            <div className="flex items-center justify-center min-h-screen">
                <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary"></div>
            </div>
        )
    }

    return (
        <Router>
            <Routes>
                {/* Auth Routes */}
                <Route path="/login" element={<LoginPage />} />

                {/* Main Routes */}
                <Route element={<Layout />}>
                    {/* Student Routes */}
                    <Route path="/" element={<StudentHome />} />
                    <Route path="/library" element={<StudentLibrary />} />
                    <Route path="/reader/:resourceId" element={<StudentReader />} />

                    {/* Teacher Routes */}
                    <Route
                        path="/teacher/dashboard"
                        element={
                            <ProtectedRoute requiredRole="teacher">
                                <TeacherDashboard />
                            </ProtectedRoute>
                        }
                    />

                    {/* Admin Routes */}
                    <Route
                        path="/admin/dashboard"
                        element={
                            <ProtectedRoute requiredRole="admin">
                                <AdminDashboard />
                            </ProtectedRoute>
                        }
                    />

                    {/* Not Found */}
                    <Route path="*" element={<NotFound />} />
                </Route>
            </Routes>
        </Router>
    )
}
