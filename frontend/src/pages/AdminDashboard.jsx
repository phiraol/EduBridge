import { useState, useEffect } from 'react'
import * as resourceService from '../services/resources'
import LoadingSpinner from '../components/common/LoadingSpinner'

export default function AdminDashboard() {
    const [stats, setStats] = useState(null)
    const [loading, setLoading] = useState(true)

    useEffect(() => {
        const fetchStats = async () => {
            try {
                const response = await resourceService.fetchResourceStatistics()
                setStats(response.data)
            } catch (error) {
                console.error('Error fetching statistics:', error)
            } finally {
                setLoading(false)
            }
        }

        fetchStats()
    }, [])

    if (loading) return <LoadingSpinner />

    return (
        <div className="min-h-screen bg-gray-50 py-8">
            <div className="container">
                {/* Header */}
                <h1 className="text-3xl font-bold text-gray-800 mb-8">Admin Dashboard</h1>

                {/* Statistics */}
                {stats && (
                    <>
                        <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
                            <div className="bg-white rounded-lg shadow p-6">
                                <p className="text-gray-600 mb-2">Total Resources</p>
                                <p className="text-3xl font-bold text-primary">{stats.total_resources}</p>
                            </div>
                            <div className="bg-white rounded-lg shadow p-6">
                                <p className="text-gray-600 mb-2">Total Downloads</p>
                                <p className="text-3xl font-bold text-secondary">{stats.total_downloads}</p>
                            </div>
                            <div className="bg-white rounded-lg shadow p-6">
                                <p className="text-gray-600 mb-2">Total Views</p>
                                <p className="text-3xl font-bold text-success">{stats.total_views}</p>
                            </div>
                            <div className="bg-white rounded-lg shadow p-6">
                                <p className="text-gray-600 mb-2">Avg Downloads/Resource</p>
                                <p className="text-3xl font-bold text-warning">
                                    {stats.total_resources > 0 
                                        ? (stats.total_downloads / stats.total_resources).toFixed(1)
                                        : 0
                                    }
                                </p>
                            </div>
                        </div>

                        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
                            {/* Resources by Grade */}
                            <div className="bg-white rounded-lg shadow p-6">
                                <h2 className="text-xl font-semibold mb-4">Resources by Grade</h2>
                                <div className="space-y-3">
                                    {Object.entries(stats.resources_by_grade).map(([grade, count]) => (
                                        <div key={grade} className="flex justify-between items-center">
                                            <span>Grade {grade}</span>
                                            <span className="bg-primary text-white px-3 py-1 rounded-full text-sm font-semibold">
                                                {count}
                                            </span>
                                        </div>
                                    ))}
                                </div>
                            </div>

                            {/* Resources by Subject */}
                            <div className="bg-white rounded-lg shadow p-6">
                                <h2 className="text-xl font-semibold mb-4">Resources by Subject</h2>
                                <div className="space-y-3">
                                    {Object.entries(stats.resources_by_subject).map(([subject, count]) => (
                                        <div key={subject} className="flex justify-between items-center">
                                            <span className="capitalize">{subject}</span>
                                            <span className="bg-secondary text-white px-3 py-1 rounded-full text-sm font-semibold">
                                                {count}
                                            </span>
                                        </div>
                                    ))}
                                </div>
                            </div>

                            {/* Resources by Type */}
                            <div className="bg-white rounded-lg shadow p-6">
                                <h2 className="text-xl font-semibold mb-4">Resources by Type</h2>
                                <div className="space-y-3">
                                    {Object.entries(stats.resources_by_type).map(([type, count]) => (
                                        <div key={type} className="flex justify-between items-center">
                                            <span className="capitalize">{type}</span>
                                            <span className="bg-success text-white px-3 py-1 rounded-full text-sm font-semibold">
                                                {count}
                                            </span>
                                        </div>
                                    ))}
                                </div>
                            </div>

                            {/* Most Downloaded */}
                            <div className="bg-white rounded-lg shadow p-6">
                                <h2 className="text-xl font-semibold mb-4">Most Downloaded</h2>
                                <div className="space-y-3">
                                    {stats.most_downloaded.map((resource) => (
                                        <div key={resource.id} className="flex justify-between items-start">
                                            <div>
                                                <p className="font-semibold text-sm">{resource.title}</p>
                                                <p className="text-xs text-gray-500">Grade {resource.grade_display}</p>
                                            </div>
                                            <span className="text-sm font-semibold">{resource.download_count}</span>
                                        </div>
                                    ))}
                                </div>
                            </div>
                        </div>
                    </>
                )}
            </div>
        </div>
    )
}
