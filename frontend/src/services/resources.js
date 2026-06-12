import api from './api'

// Get all grades
export const fetchGrades = () => api.get('/resources/grades/')

// Get all subjects
export const fetchSubjects = () => api.get('/resources/subjects/')

// Get resources
export const fetchResources = (params = {}) => {
    return api.get('/resources/resources/', { params })
}

// Get single resource
export const fetchResource = (id) => api.get(`/resources/resources/${id}/`)

// Search resources
export const searchResources = (query, params = {}) => {
    return api.get('/resources/resources/', {
        params: { search: query, ...params }
    })
}

// Get featured resources
export const fetchFeaturedResources = () => api.get('/resources/resources/featured/')

// Get recent resources
export const fetchRecentResources = () => api.get('/resources/resources/recent/')

// Get popular resources
export const fetchPopularResources = () => api.get('/resources/resources/popular/')

// Get resource statistics
export const fetchResourceStatistics = () => api.get('/resources/resources/statistics/')

// Record resource view
export const recordView = (resourceId) => {
    return api.post(`/resources/resources/${resourceId}/view/`)
}

// Record resource download
export const recordDownload = (resourceId) => {
    return api.post(`/resources/resources/${resourceId}/download/`)
}

// Upload resource (teacher)
export const uploadResource = (formData) => {
    return api.post('/resources/resources/', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
    })
}

// Update resource (teacher)
export const updateResource = (id, data) => {
    return api.patch(`/resources/resources/${id}/`, data)
}

// Delete resource (teacher)
export const deleteResource = (id) => {
    return api.delete(`/resources/resources/${id}/`)
}

// Get teacher's resources
export const fetchTeacherResources = (params = {}) => {
    return api.get('/resources/my-resources/', { params })
}

// Get unique tags
export const fetchUniqueTags = () => {
    return api.get('/resources/tags/unique_tags/')
}
