import { Outlet, useLocation } from 'react-router-dom'
import Header from './Header'
import Footer from './Footer'

export default function Layout() {
    const location = useLocation()
    const hideLayoutPaths = ['/login']
    const shouldHideLayout = hideLayoutPaths.includes(location.pathname)

    if (shouldHideLayout) {
        return <Outlet />
    }

    return (
        <div className="flex flex-col min-h-screen">
            <Header />
            <main className="flex-1">
                <Outlet />
            </main>
            <Footer />
        </div>
    )
}
