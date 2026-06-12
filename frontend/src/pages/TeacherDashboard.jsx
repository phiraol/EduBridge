import { useState, useEffect } from 'react'
import { useAuth } from '../hooks/useAuth'
import * as resourceService from '../services/resources'
import ResourceUploadForm from '../components/teacher/ResourceUploadForm'
import ResourceTable from '../components/teacher/ResourceTable'
import LoadingSpinner from '../components/common/LoadingSpinner'

export default function TeacherDashboard() {
    const { user } = useAuth()
    const [showUploadForm, setShowUploadForm] = useState(false)
    const [resources, setResources] = useState([])
    const [loading, setLoading] = useState(true)
    const [stats, setStats] = useState({
        total_uploads: 0,
        recent_uploads: 0,
    })

    useEffect(() => {
        fetchTeacherResources()
    }, [])

    const fetchTeacherResources = async () => {
        try {
            setLoading(true)
            const response = await resourceService.fetchTeacherResources()
            setResources(response.data.results || response.data)
            
            // Calculate stats
            setStats({
                total_uploads: response.data.count || response.data.length,
                recent_uploads: response.data.filter(r => {
                    const date = new Date(r.created_at)
                    return (new Date() - date) < 30 * 24 * 60 * 60 * 1000
                }).length,
            })
        } catch (error) {
            console.error('Error fetching resources:', error)
        } finally {
            setLoading(false)
        }
    }

    const handleUploadSuccess = () => {
        setShowUploadForm(false)
        fetchTeacherResources()
    }

    if (loading) return <LoadingSpinner />

    return (
        <div className="min-h-screen bg-gray-50 py-8">
            <div className="container">
                {/* Header */}
                <div className="mb-8">
                    <h1 className="text-3xl font-bold text-gray-800 mb-2">Teacher Dashboard</h1>
                    <p className="text-gray-600">Welcome, {user?.full_name}!</p>
                </div>

                {/* Statistics */}
                <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
                    <div className="bg-white rounded-lg shadow p-6">
                        <p className="text-gray-600 mb-2">Total Uploads</p>
                        <p className="text-3xl font-bold text-primary">{stats.total_uploads}</p>
                    </div>
                    <div className="bg-white rounded-lg shadow p-6">
                        <p className="text-gray-600 mb-2">Recent (30 days)</p>
                        <p className="text-3xl font-bold text-secondary">{stats.recent_uploads}</p>
                    </div>
                    <div className="bg-white rounded-lg shadow p-6">
                        <p className="text-gray-600 mb-2">School</p>
                        <p className="text-xl font-semibold text-gray-800">{user?.school_name || 'N/A'}</p>
                    </div>
                </div>

                {/* Actions */}
                <div className="mb-8">
                    <button
                        onClick={() => setShowUploadForm(!showUploadForm)}
                        className="px-6 py-3 bg-primary text-white rounded-lg font-semibold hover:bg-blue-700 transition"
                    >
                        {showUploadForm ? 'Cancel' : 'Upload New Resource'}
                    </button>
                </div>

                {/* Upload Form */}
                {showUploadForm && (
                    <div className="bg-white rounded-lg shadow p-8 mb-8">
                        <ResourceUploadForm onSuccess={handleUploadSuccess} />
                    </div>
                )}

                {/* Resources Table */}
                <div className="bg-white rounded-lg shadow overflow-hidden">
                    <div className="p-6 border-b">
                        <h2 className="text-xl font-semibold">Your Resources</h2>
                    </div>
                    <ResourceTable
                        resources={resources}
                        onRefresh={fetchTeacherResources}
                    />
                </div>
            </div>
        </div>
    )
}
