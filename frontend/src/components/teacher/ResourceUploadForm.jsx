import { useState } from 'react'
import * as resourceService from '../../services/resources'

export default function ResourceUploadForm({ onSuccess }) {
    const [formData, setFormData] = useState({
        title: '',
        description: '',
        grade: '',
        subject: '',
        resource_type: 'textbook',
        language: 'english',
        file: null,
        author: '',
        pages: '',
        tags: [],
    })
    const [loading, setLoading] = useState(false)
    const [error, setError] = useState('')

    const handleChange = (e) => {
        const { name, value } = e.target
        setFormData(prev => ({ ...prev, [name]: value }))
    }

    const handleFileChange = (e) => {
        const file = e.target.files[0]
        if (file) {
            if (file.size > 104857600) { // 100MB
                setError('File size must be less than 100MB')
                return
            }
            setFormData(prev => ({ ...prev, file }))
            setError('')
        }
    }

    const handleSubmit = async (e) => {
        e.preventDefault()
        setLoading(true)
        setError('')

        try {
            const data = new FormData()
            Object.keys(formData).forEach(key => {
                if (key === 'tags') {
                    formData[key].forEach(tag => data.append('tags', tag))
                } else if (formData[key] !== null && formData[key] !== '') {
                    data.append(key, formData[key])
                }
            })

            await resourceService.uploadResource(data)
            onSuccess()
        } catch (err) {
            setError(err.response?.data?.detail || 'Upload failed. Please try again.')
        } finally {
            setLoading(false)
        }
    }

    return (
        <form onSubmit={handleSubmit}>
            {error && (
                <div className="mb-4 p-4 bg-red-100 border border-red-400 text-red-700 rounded">
                    {error}
                </div>
            )}

            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                {/* Title */}
                <div className="md:col-span-2">
                    <label className="block font-semibold mb-2">Title*</label>
                    <input
                        type="text"
                        name="title"
                        value={formData.title}
                        onChange={handleChange}
                        required
                        className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:border-primary"
                        placeholder="Enter resource title"
                    />
                </div>

                {/* Description */}
                <div className="md:col-span-2">
                    <label className="block font-semibold mb-2">Description</label>
                    <textarea
                        name="description"
                        value={formData.description}
                        onChange={handleChange}
                        className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:border-primary"
                        placeholder="Enter resource description"
                        rows="4"
                    />
                </div>

                {/* Grade */}
                <div>
                    <label className="block font-semibold mb-2">Grade*</label>
                    <select
                        name="grade"
                        value={formData.grade}
                        onChange={handleChange}
                        required
                        className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:border-primary"
                    >
                        <option value="">Select Grade</option>
                        <option value="9">Grade 9</option>
                        <option value="10">Grade 10</option>
                        <option value="11">Grade 11</option>
                        <option value="12">Grade 12</option>
                    </select>
                </div>

                {/* Subject */}
                <div>
                    <label className="block font-semibold mb-2">Subject*</label>
                    <select
                        name="subject"
                        value={formData.subject}
                        onChange={handleChange}
                        required
                        className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:border-primary"
                    >
                        <option value="">Select Subject</option>
                        <option value="mathematics">Mathematics</option>
                        <option value="physics">Physics</option>
                        <option value="chemistry">Chemistry</option>
                        <option value="biology">Biology</option>
                        <option value="english">English</option>
                        <option value="history">History</option>
                        <option value="geography">Geography</option>
                        <option value="civic">Civic Education</option>
                    </select>
                </div>

                {/* Type */}
                <div>
                    <label className="block font-semibold mb-2">Resource Type</label>
                    <select
                        name="resource_type"
                        value={formData.resource_type}
                        onChange={handleChange}
                        className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:border-primary"
                    >
                        <option value="textbook">Digital Textbook</option>
                        <option value="notes">Teacher Notes</option>
                        <option value="exam">Past Exam Paper</option>
                        <option value="exercise">Practice Exercise</option>
                        <option value="guide">Study Guide</option>
                    </select>
                </div>

                {/* Language */}
                <div>
                    <label className="block font-semibold mb-2">Language</label>
                    <select
                        name="language"
                        value={formData.language}
                        onChange={handleChange}
                        className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:border-primary"
                    >
                        <option value="english">English</option>
                        <option value="amharic">Amharic</option>
                        <option value="oromifa">Oromifa</option>
                    </select>
                </div>

                {/* Author */}
                <div>
                    <label className="block font-semibold mb-2">Author</label>
                    <input
                        type="text"
                        name="author"
                        value={formData.author}
                        onChange={handleChange}
                        className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:border-primary"
                        placeholder="Resource author"
                    />
                </div>

                {/* Pages */}
                <div>
                    <label className="block font-semibold mb-2">Number of Pages</label>
                    <input
                        type="number"
                        name="pages"
                        value={formData.pages}
                        onChange={handleChange}
                        className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:border-primary"
                        placeholder="Page count"
                    />
                </div>

                {/* File */}
                <div className="md:col-span-2">
                    <label className="block font-semibold mb-2">File (PDF, DOC, etc.)*</label>
                    <input
                        type="file"
                        onChange={handleFileChange}
                        required
                        accept=".pdf,.doc,.docx,.xls,.xlsx,.ppt,.pptx,.txt"
                        className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:border-primary"
                    />
                    <p className="text-sm text-gray-600 mt-1">Max size: 100MB</p>
                </div>
            </div>

            {/* Submit */}
            <div className="mt-6 flex gap-4">
                <button
                    type="submit"
                    disabled={loading}
                    className="px-6 py-2 bg-primary text-white rounded-lg font-semibold hover:bg-blue-700 transition disabled:opacity-50"
                >
                    {loading ? 'Uploading...' : 'Upload Resource'}
                </button>
            </div>
        </form>
    )
}
