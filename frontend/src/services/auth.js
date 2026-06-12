import api from './api'
import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1'

// Register new teacher
export const registerTeacher = (data) => {
    return axios.post(`${API_BASE_URL}/auth/teachers/register/`, data)
}

// Login
export const login = (username, password) => {
    return axios.post(`${API_BASE_URL}/auth/login/`, { username, password })
}

// Refresh token
export const refreshToken = (refreshToken) => {
    return axios.post(`${API_BASE_URL}/auth/refresh/`, { refresh: refreshToken })
}

// Get current user
export const getCurrentUser = () => {
    return api.get('/auth/me/')
}

// Update user profile
export const updateProfile = (data) => {
    return api.put('/auth/me/update/', data)
}

// Change password
export const changePassword = (oldPassword, newPassword, newPassword2) => {
    return api.post('/auth/me/change-password/', {
        old_password: oldPassword,
        new_password: newPassword,
        new_password2: newPassword2,
    })
}

// Logout
export const logout = () => {
    // Clear tokens
    localStorage.removeItem('access_token')
    localStorage.removeItem('refresh_token')
    localStorage.removeItem('user')
    return api.post('/auth/logout/')
}

// Get teacher profile
export const getTeacherProfile = () => {
    return api.get('/auth/profiles/my_profile/')
}
