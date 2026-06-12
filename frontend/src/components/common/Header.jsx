import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../../hooks/useAuth'

export default function Header() {
    const navigate = useNavigate()
    const { user, isAuthenticated, logout } = useAuth()
    const [mobileMenuOpen, setMobileMenuOpen] = useState(false)

    const handleLogout = () => {
        logout()
        navigate('/')
        setMobileMenuOpen(false)
    }

    return (
        <header className="bg-white shadow sticky top-0 z-50">
            <div className="container">
                <div className="flex justify-between items-center py-4">
                    {/* Logo */}
                    <Link to="/" className="text-2xl font-bold text-primary">
                        EduBridge
                    </Link>

                    {/* Desktop Navigation */}
                    <nav className="hidden md:flex space-x-6 items-center">
                        <Link to="/" className="text-gray-700 hover:text-primary transition">
                            Home
                        </Link>
                        <Link to="/library" className="text-gray-700 hover:text-primary transition">
                            Library
                        </Link>

                        {isAuthenticated ? (
                            <>
                                {user?.role === 'teacher' && (
                                    <Link
                                        to="/teacher/dashboard"
                                        className="text-gray-700 hover:text-primary transition"
                                    >
                                        My Dashboard
                                    </Link>
                                )}
                                {user?.role === 'admin' && (
                                    <Link
                                        to="/admin/dashboard"
                                        className="text-gray-700 hover:text-primary transition"
                                    >
                                        Admin
                                    </Link>
                                )}
                                <div className="flex items-center space-x-4">
                                    <span className="text-sm text-gray-600">{user?.full_name}</span>
                                    <button
                                        onClick={handleLogout}
                                        className="px-4 py-2 bg-red-500 text-white rounded-lg hover:bg-red-600 transition"
                                    >
                                        Logout
                                    </button>
                                </div>
                            </>
                        ) : (
                            <Link
                                to="/login"
                                className="px-4 py-2 bg-primary text-white rounded-lg hover:bg-blue-700 transition"
                            >
                                Login
                            </Link>
                        )}
                    </nav>

                    {/* Mobile Menu Button */}
                    <button
                        className="md:hidden"
                        onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
                    >
                        <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6h16M4 12h16M4 18h16" />
                        </svg>
                    </button>
                </div>

                {/* Mobile Menu */}
                {mobileMenuOpen && (
                    <nav className="md:hidden pb-4 space-y-2">
                        <Link
                            to="/"
                            className="block px-4 py-2 text-gray-700 hover:bg-gray-100 rounded"
                            onClick={() => setMobileMenuOpen(false)}
                        >
                            Home
                        </Link>
                        <Link
                            to="/library"
                            className="block px-4 py-2 text-gray-700 hover:bg-gray-100 rounded"
                            onClick={() => setMobileMenuOpen(false)}
                        >
                            Library
                        </Link>

                        {isAuthenticated ? (
                            <>
                                {user?.role === 'teacher' && (
                                    <Link
                                        to="/teacher/dashboard"
                                        className="block px-4 py-2 text-gray-700 hover:bg-gray-100 rounded"
                                        onClick={() => setMobileMenuOpen(false)}
                                    >
                                        My Dashboard
                                    </Link>
                                )}
                                {user?.role === 'admin' && (
                                    <Link
                                        to="/admin/dashboard"
                                        className="block px-4 py-2 text-gray-700 hover:bg-gray-100 rounded"
                                        onClick={() => setMobileMenuOpen(false)}
                                    >
                                        Admin
                                    </Link>
                                )}
                                <button
                                    onClick={handleLogout}
                                    className="w-full text-left px-4 py-2 text-red-500 hover:bg-gray-100 rounded"
                                >
                                    Logout
                                </button>
                            </>
                        ) : (
                            <Link
                                to="/login"
                                className="block px-4 py-2 bg-primary text-white rounded hover:bg-blue-700"
                                onClick={() => setMobileMenuOpen(false)}
                            >
                                Login
                            </Link>
                        )}
                    </nav>
                )}
            </div>
        </header>
    )
}
