import { useNavigate } from 'react-router-dom'

export default function ResourceCard({ resource }) {
    const navigate = useNavigate()

    return (
        <div
            className="bg-white rounded-lg shadow hover:shadow-lg transition cursor-pointer overflow-hidden"
            onClick={() => navigate(`/reader/${resource.id}`)}
        >
            {/* Header */}
            <div className="bg-gradient-to-r from-primary to-secondary h-24 flex items-center justify-center">
                <div className="text-white text-center px-4">
                    <p className="text-xs font-semibold">Grade {resource.grade_display}</p>
                    <p className="text-sm font-semibold">{resource.subject_display}</p>
                </div>
            </div>

            {/* Content */}
            <div className="p-4">
                <h3 className="font-semibold text-gray-800 mb-2 line-clamp-2 h-14">
                    {resource.title}
                </h3>

                <div className="text-xs text-gray-600 mb-3">
                    <p>Type: {resource.resource_type_display}</p>
                    {resource.pages && <p>Pages: {resource.pages}</p>}
                </div>

                {/* Footer Stats */}
                <div className="flex justify-between text-xs text-gray-500 border-t pt-3">
                    <span>👁️ {resource.view_count}</span>
                    <span>⬇️ {resource.download_count}</span>
                    <span>📅 {new Date(resource.created_at).toLocaleDateString()}</span>
                </div>
            </div>
        </div>
    )
}
