import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import * as resourceService from '../services/resources'
import ResourceCard from '../components/student/ResourceCard'
import LoadingSpinner from '../components/common/LoadingSpinner'

export default function StudentLibrary() {
    const navigate = useNavigate()
    const [grades, setGrades] = useState([])
    const [subjects, setSubjects] = useState([])
    const [resources, setResources] = useState([])
    const [selectedGrade, setSelectedGrade] = useState(null)
    const [selectedSubject, setSelectedSubject] = useState(null)
    const [searchQuery, setSearchQuery] = useState('')
    const [loading, setLoading] = useState(true)

    useEffect(() => {
        const fetchInitialData = async () => {
            try {
                const [gradesRes, subjectsRes] = await Promise.all([
                    resourceService.fetchGrades(),
                    resourceService.fetchSubjects(),
                ])
                setGrades(gradesRes.data)
                setSubjects(subjectsRes.data)
            } catch (error) {
                console.error('Error fetching initial data:', error)
            } finally {
                setLoading(false)
            }
        }

        fetchInitialData()
    }, [])

    useEffect(() => {
        const fetchResources = async () => {
            setLoading(true)
            try {
                const params = {
                    ...(selectedGrade && { grade: selectedGrade }),
                    ...(selectedSubject && { subject: selectedSubject }),
                    ...(searchQuery && { search: searchQuery }),
                }
                const response = await resourceService.fetchResources(params)
                setResources(response.data.results || response.data)
            } catch (error) {
                console.error('Error fetching resources:', error)
            } finally {
                setLoading(false)
            }
        }

        const timer = setTimeout(() => {
            fetchResources()
        }, 300)

        return () => clearTimeout(timer)
    }, [selectedGrade, selectedSubject, searchQuery])

    if (loading && grades.length === 0) return <LoadingSpinner />

    return (
        <div className="min-h-screen bg-gray-50 py-8">
            <div className="container">
                <h1 className="text-3xl font-bold mb-8">Learning Library</h1>

                {/* Filters */}
                <div className="bg-white rounded-lg shadow p-6 mb-8">
                    <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
                        {/* Search */}
                        <div>
                            <label className="block text-sm font-semibold mb-2">Search</label>
                            <input
                                type="text"
                                value={searchQuery}
                                onChange={(e) => setSearchQuery(e.target.value)}
                                placeholder="Search resources..."
                                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:border-primary"
                            />
                        </div>

                        {/* Grade Filter */}
                        <div>
                            <label className="block text-sm font-semibold mb-2">Grade</label>
                            <select
                                value={selectedGrade || ''}
                                onChange={(e) => setSelectedGrade(e.target.value || null)}
                                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:border-primary"
                            >
                                <option value="">All Grades</option>
                                {grades.map((grade) => (
                                    <option key={grade.id} value={grade.id}>
                                        Grade {grade.grade_number}
                                    </option>
                                ))}
                            </select>
                        </div>

                        {/* Subject Filter */}
                        <div>
                            <label className="block text-sm font-semibold mb-2">Subject</label>
                            <select
                                value={selectedSubject || ''}
                                onChange={(e) => setSelectedSubject(e.target.value || null)}
                                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:border-primary"
                            >
                                <option value="">All Subjects</option>
                                {subjects.map((subject) => (
                                    <option key={subject.id} value={subject.id}>
                                        {subject.subject_display}
                                    </option>
                                ))}
                            </select>
                        </div>

                        {/* Reset Button */}
                        <div className="flex items-end">
                            <button
                                onClick={() => {
                                    setSelectedGrade(null)
                                    setSelectedSubject(null)
                                    setSearchQuery('')
                                }}
                                className="w-full px-4 py-2 bg-gray-500 text-white rounded-lg hover:bg-gray-600 transition"
                            >
                                Reset Filters
                            </button>
                        </div>
                    </div>
                </div>

                {/* Results */}
                {loading ? (
                    <LoadingSpinner />
                ) : resources.length > 0 ? (
                    <div>
                        <p className="text-gray-600 mb-6">Found {resources.length} resources</p>
                        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
                            {resources.map((resource) => (
                                <ResourceCard key={resource.id} resource={resource} />
                            ))}
                        </div>
                    </div>
                ) : (
                    <div className="bg-white rounded-lg shadow p-12 text-center">
                        <p className="text-gray-500 text-lg">No resources found. Try adjusting your filters.</p>
                    </div>
                )}
            </div>
        </div>
    )
}
