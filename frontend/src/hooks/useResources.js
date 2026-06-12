import { useState, useEffect } from 'react'
import * as resourceService from '../services/resources'

export const useResources = (grade = null, subject = null, searchQuery = '') => {
    const [resources, setResources] = useState([])
    const [loading, setLoading] = useState(false)
    const [error, setError] = useState(null)

    useEffect(() => {
        const fetchResources = async () => {
            setLoading(true)
            try {
                const params = {
                    ...(grade && { grade }),
                    ...(subject && { subject }),
                    ...(searchQuery && { search: searchQuery }),
                }
                const response = await resourceService.fetchResources(params)
                setResources(response.data.results || response.data)
                setError(null)
            } catch (err) {
                setError(err.message)
                setResources([])
            } finally {
                setLoading(false)
            }
        }

        fetchResources()
    }, [grade, subject, searchQuery])

    return { resources, loading, error }
}

export const useResourceDetail = (resourceId) => {
    const [resource, setResource] = useState(null)
    const [loading, setLoading] = useState(false)
    const [error, setError] = useState(null)

    useEffect(() => {
        if (!resourceId) return

        const fetchResource = async () => {
            setLoading(true)
            try {
                const response = await resourceService.fetchResource(resourceId)
                setResource(response.data)
                setError(null)
            } catch (err) {
                setError(err.message)
            } finally {
                setLoading(false)
            }
        }

        fetchResource()
    }, [resourceId])

    return { resource, loading, error }
}

export const useFeaturedResources = () => {
    const [resources, setResources] = useState([])
    const [loading, setLoading] = useState(false)

    useEffect(() => {
        const fetch = async () => {
            setLoading(true)
            try {
                const response = await resourceService.fetchFeaturedResources()
                setResources(response.data)
            } finally {
                setLoading(false)
            }
        }
        fetch()
    }, [])

    return { resources, loading }
}
