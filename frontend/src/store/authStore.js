import { create } from 'zustand'
import { persist } from 'zustand/middleware'

export const useAuthStore = create(
    persist(
        (set) => ({
            user: null,
            accessToken: null,
            refreshToken: null,
            isAuthenticated: false,

            setAuth: (user, accessToken, refreshToken) => {
                set({
                    user,
                    accessToken,
                    refreshToken,
                    isAuthenticated: true,
                })
                localStorage.setItem('access_token', accessToken)
                localStorage.setItem('refresh_token', refreshToken)
            },

            clearAuth: () => {
                set({
                    user: null,
                    accessToken: null,
                    refreshToken: null,
                    isAuthenticated: false,
                })
                localStorage.removeItem('access_token')
                localStorage.removeItem('refresh_token')
            },

            updateUser: (user) => {
                set({ user })
            },

            setAccessToken: (accessToken) => {
                set({ accessToken })
                localStorage.setItem('access_token', accessToken)
            },
        }),
        {
            name: 'auth-storage',
        }
    )
)
