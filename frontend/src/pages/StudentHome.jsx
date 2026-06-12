import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import * as resourceService from '../services/resources'
import ResourceCard from '../components/student/ResourceCard'
import LoadingSpinner from '../components/common/LoadingSpinner'

export default function StudentHome() {
    const navigate = useNavigate()
    const [featuredResources, setFeaturedResources] = useState([])
    const [recentResources, setRecentResources] = useState([])
    const [stats, setStats] = useState(null)
    const [loading, setLoading] = useState(true)

    useEffect(() => {
        const fetchData = async () => {
            try {
                const [featured, recent, statistics] = await Promise.all([
                    resourceService.fetchFeaturedResources(),
                    resourceService.fetchRecentResources(),
                    resourceService.fetchResourceStatistics(),
                ])

                setFeaturedResources(featured.data)
                setRecentResources(recent.data)
                setStats(statistics.data)
            } catch (error) {
                console.error('Error fetching resources:', error)
            } finally {
                setLoading(false)
            }
        }

        fetchData()
    }, [])

    if (loading) return <LoadingSpinner />

    return (
        <div className="min-h-screen">
            {/* Hero Section */}
            <section className="bg-gradient-to-r from-primary to-secondary text-white py-16 px-4">
                <div className="container">
                    <h1 className="text-4xl font-bold mb-4">Welcome to EduBridge</h1>
                    <p className="text-xl mb-8">Access digital textbooks and learning materials for your education</p>
                    <button
                        onClick={() => navigate('/library')}
                        className="bg-white text-primary px-8 py-3 rounded-lg font-semibold hover:bg-gray-100 transition"
                    >
                        Browse Library
                    </button>
                </div>
            </section>

            {/* Statistics */}
            {stats && (
                <section className="py-12 bg-white">
                    <div className="container">
                        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
                            <div className="text-center">
                                <div className="text-4xl font-bold text-primary">{stats.total_resources}</div>
                                <div className="text-gray-600 mt-2">Learning Resources</div>
                            </div>
                            <div className="text-center">
                                <div className="text-4xl font-bold text-primary">{stats.total_downloads}</div>
                                <div className="text-gray-600 mt-2">Downloads</div>
                            </div>
                            <div className="text-center">
                                <div className="text-4xl font-bold text-primary">{stats.total_views}</div>
                                <div className="text-gray-600 mt-2">Views</div>
                            </div>
                        </div>
                    </div>
                </section>
            )}

            {/* Featured Resources */}
            {featuredResources.length > 0 && (
                <section className="py-16 bg-gray-50">
                    <div className="container">
                        <h2 className="text-3xl font-bold mb-12">Featured Resources</h2>
                        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
                            {featuredResources.map((resource) => (
                                <ResourceCard key={resource.id} resource={resource} />
                            ))}
                        </div>
                    </div>
                </section>
            )}

            {/* Recent Resources */}
            {recentResources.length > 0 && (
                <section className="py-16">
                    <div className="container">
                        <h2 className="text-3xl font-bold mb-12">Recently Added</h2>
                        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
                            {recentResources.map((resource) => (
                                <ResourceCard key={resource.id} resource={resource} />
                            ))}
                        </div>
                    </div>
                </section>
            )}

            {/* CTA Section */}
            <section className="bg-primary text-white py-12 px-4">
                <div className="container text-center">
                    <h2 className="text-2xl font-bold mb-4">Ready to Start Learning?</h2>
                    <button
                        onClick={() => navigate('/library')}
                        className="bg-white text-primary px-8 py-3 rounded-lg font-semibold hover:bg-gray-100 transition"
                    >
                        Explore Full Library
                    </button>
                </div>
            </section>
        </div>
    )
}
