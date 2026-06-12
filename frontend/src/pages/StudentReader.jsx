import { useParams, useNavigate } from 'react-router-dom'
import { useEffect, useState } from 'react'
import { useResourceDetail } from '../hooks/useResources'
import * as resourceService from '../services/resources'
import LoadingSpinner from '../components/common/LoadingSpinner'

export default function StudentReader() {
    const { resourceId } = useParams()
    const navigate = useNavigate()
    const { resource, loading, error } = useResourceDetail(resourceId)
    const [downloadedAt, setDownloadedAt] = useState(null)

    useEffect(() => {
        if (resource) {
            // Record view
            resourceService.recordView(resourceId)
        }
    }, [resource, resourceId])

    const handleDownload = async () => {
        try {
            await resourceService.recordDownload(resourceId)
            setDownloadedAt(new Date())
            // In real implementation, this would download the file
            window.open(resource.file, '_blank')
        } catch (error) {
            console.error('Error downloading resource:', error)
        }
    }

    if (loading) return <LoadingSpinner />

    if (error || !resource) {
        return (
            <div className="min-h-screen flex items-center justify-center">
                <div className="text-center">
                    <h1 className="text-2xl font-bold text-gray-800 mb-4">Resource Not Found</h1>
                    <button
                        onClick={() => navigate('/library')}
                        className="px-6 py-2 bg-primary text-white rounded-lg hover:bg-blue-700 transition"
                    >
                        Back to Library
                    </button>
                </div>
            </div>
        )
    }

    return (
        <div className="min-h-screen bg-gray-50">
            <div className="container py-8">
                {/* Header */}
                <div className="mb-8">
                    <button
                        onClick={() => navigate('/library')}
                        className="text-primary hover:underline mb-4"
                    >
                        ← Back to Library
                    </button>
                    <h1 className="text-3xl font-bold text-gray-800 mb-2">{resource.title}</h1>
                    <p className="text-gray-600">
                        Grade {resource.grade_display} • {resource.subject_display} • {resource.resource_type_display}
                    </p>
                </div>

                <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
                    {/* Main Content */}
                    <div className="lg:col-span-2 bg-white rounded-lg shadow p-8">
                        {/* PDF Viewer Placeholder */}
                        <div className="bg-gray-100 rounded-lg h-96 flex items-center justify-center mb-8">
                            <div className="text-center">
                                <p className="text-gray-600 mb-4">PDF Viewer</p>
                                <p className="text-sm text-gray-500">{resource.pages || 'N/A'} pages</p>
                            </div>
                        </div>

                        {/* Description */}
                        <h2 className="text-xl font-semibold mb-4">About This Resource</h2>
                        <p className="text-gray-600 mb-8">{resource.description}</p>

                        {/* Details */}
                        <h2 className="text-xl font-semibold mb-4">Details</h2>
                        <div className="grid grid-cols-2 gap-4 text-sm">
                            <div>
                                <p className="text-gray-600">Author</p>
                                <p className="font-semibold">{resource.author || 'Not specified'}</p>
                            </div>
                            <div>
                                <p className="text-gray-600">Version</p>
                                <p className="font-semibold">{resource.version}</p>
                            </div>
                            <div>
                                <p className="text-gray-600">Uploaded by</p>
                                <p className="font-semibold">{resource.teacher_name}</p>
                            </div>
                            <div>
                                <p className="text-gray-600">Language</p>
                                <p className="font-semibold">{resource.language_display}</p>
                            </div>
                        </div>
                    </div>

                    {/* Sidebar */}
                    <div>
                        <div className="bg-white rounded-lg shadow p-6 sticky top-4">
                            {/* Download Button */}
                            <button
                                onClick={handleDownload}
                                className="w-full bg-primary text-white font-semibold py-3 rounded-lg hover:bg-blue-700 transition mb-4"
                            >
                                Download PDF
                            </button>

                            {downloadedAt && (
                                <p className="text-sm text-green-600 mb-4">✓ Downloaded successfully</p>
                            )}

                            {/* Statistics */}
                            <div className="border-t pt-4">
                                <h3 className="font-semibold mb-4">Statistics</h3>
                                <div className="space-y-3 text-sm">
                                    <div className="flex justify-between">
                                        <span className="text-gray-600">Views</span>
                                        <span className="font-semibold">{resource.view_count}</span>
                                    </div>
                                    <div className="flex justify-between">
                                        <span className="text-gray-600">Downloads</span>
                                        <span className="font-semibold">{resource.download_count}</span>
                                    </div>
                                    <div className="flex justify-between">
                                        <span className="text-gray-600">Uploaded</span>
                                        <span className="font-semibold">{new Date(resource.created_at).toLocaleDateString()}</span>
                                    </div>
                                </div>
                            </div>

                            {/* Teacher Info */}
                            {resource.teacher_email && (
                                <div className="border-t mt-4 pt-4">
                                    <h3 className="font-semibold mb-2">Teacher Contact</h3>
                                    <a
                                        href={`mailto:${resource.teacher_email}`}
                                        className="text-primary hover:underline text-sm"
                                    >
                                        {resource.teacher_email}
                                    </a>
                                </div>
                            )}
                        </div>
                    </div>
                </div>
            </div>
        </div>
    )
}
