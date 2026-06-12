import { useState } from 'react'
import * as resourceService from '../../services/resources'
import DeleteConfirmation from './DeleteConfirmation'

export default function ResourceTable({ resources, onRefresh }) {
    const [deleteConfirm, setDeleteConfirm] = useState(null)
    const [deleting, setDeleting] = useState(false)

    const handleDelete = async (id) => {
        setDeleting(true)
        try {
            await resourceService.deleteResource(id)
            onRefresh()
            setDeleteConfirm(null)
        } catch (error) {
            console.error('Error deleting resource:', error)
        } finally {
            setDeleting(false)
        }
    }

    if (resources.length === 0) {
        return (
            <div className="p-6 text-center text-gray-500">
                No resources yet. Upload your first resource to get started!
            </div>
        )
    }

    return (
        <div className="overflow-x-auto">
            <table className="w-full">
                <thead className="bg-gray-100 border-b">
                    <tr>
                        <th className="text-left px-6 py-3 font-semibold">Title</th>
                        <th className="text-left px-6 py-3 font-semibold">Grade</th>
                        <th className="text-left px-6 py-3 font-semibold">Subject</th>
                        <th className="text-left px-6 py-3 font-semibold">Type</th>
                        <th className="text-center px-6 py-3 font-semibold">Views</th>
                        <th className="text-center px-6 py-3 font-semibold">Downloads</th>
                        <th className="text-center px-6 py-3 font-semibold">Actions</th>
                    </tr>
                </thead>
                <tbody>
                    {resources.map((resource) => (
                        <tr key={resource.id} className="border-b hover:bg-gray-50">
                            <td className="px-6 py-4">{resource.title}</td>
                            <td className="px-6 py-4">{resource.grade_display}</td>
                            <td className="px-6 py-4">{resource.subject_display}</td>
                            <td className="px-6 py-4">{resource.resource_type_display}</td>
                            <td className="px-6 py-4 text-center">{resource.view_count}</td>
                            <td className="px-6 py-4 text-center">{resource.download_count}</td>
                            <td className="px-6 py-4 text-center">
                                <button
                                    onClick={() => setDeleteConfirm(resource.id)}
                                    className="text-red-500 hover:text-red-700 font-semibold text-sm"
                                >
                                    Delete
                                </button>
                            </td>
                        </tr>
                    ))}
                </tbody>
            </table>

            {/* Delete Confirmation */}
            {deleteConfirm && (
                <DeleteConfirmation
                    onConfirm={() => handleDelete(deleteConfirm)}
                    onCancel={() => setDeleteConfirm(null)}
                    loading={deleting}
                />
            )}
        </div>
    )
}
