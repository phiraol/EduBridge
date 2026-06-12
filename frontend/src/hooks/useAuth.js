import { useEffect, useState } from 'react'
import { useAuthStore } from '../store/authStore'
import * as authService from '../services/auth'

export const useAuth = () => {
    const { user, setAuth, clearAuth, isAuthenticated } = useAuthStore()
    const [isLoading, setIsLoading] = useState(true)

    useEffect(() => {
        const initAuth = async () => {
            try {
                const accessToken = localStorage.getItem('access_token')
                const refreshToken = localStorage.getItem('refresh_token')

                if (accessToken && refreshToken) {
                    const response = await authService.getCurrentUser()
                    setAuth(response.data, accessToken, refreshToken)
                }
            } catch (error) {
                clearAuth()
            } finally {
                setIsLoading(false)
            }
        }

        initAuth()
    }, [])

    const login = async (username, password) => {
        const response = await authService.login(username, password)
        setAuth(response.data.user, response.data.access, response.data.refresh)
        return response.data
    }

    const logout = () => {
        clearAuth()
    }

    return {
        user,
        isAuthenticated,
        isLoading,
        login,
        logout,
    }
}
