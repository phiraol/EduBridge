export default function Footer() {
    const currentYear = new Date().getFullYear()

    return (
        <footer className="bg-dark text-white py-12 mt-12">
            <div className="container">
                <div className="grid grid-cols-1 md:grid-cols-4 gap-8 mb-8">
                    {/* About */}
                    <div>
                        <h3 className="font-semibold mb-4">About EduBridge</h3>
                        <p className="text-gray-300 text-sm">
                            Providing digital learning resources to rural schools in Ethiopia
                        </p>
                    </div>

                    {/* Quick Links */}
                    <div>
                        <h3 className="font-semibold mb-4">Quick Links</h3>
                        <ul className="text-gray-300 text-sm space-y-2">
                            <li><a href="/" className="hover:text-white transition">Home</a></li>
                            <li><a href="/library" className="hover:text-white transition">Library</a></li>
                            <li><a href="/login" className="hover:text-white transition">Login</a></li>
                        </ul>
                    </div>

                    {/* Support */}
                    <div>
                        <h3 className="font-semibold mb-4">Support</h3>
                        <ul className="text-gray-300 text-sm space-y-2">
                            <li><a href="#" className="hover:text-white transition">Documentation</a></li>
                            <li><a href="#" className="hover:text-white transition">Contact Us</a></li>
                            <li><a href="#" className="hover:text-white transition">FAQ</a></li>
                        </ul>
                    </div>

                    {/* Contact */}
                    <div>
                        <h3 className="font-semibold mb-4">Contact</h3>
                        <p className="text-gray-300 text-sm mb-2">Email: support@edubridge.edu.et</p>
                        <p className="text-gray-300 text-sm">Wollega Zone, Oromia Region, Ethiopia</p>
                    </div>
                </div>

                {/* Bottom */}
                <div className="border-t border-gray-700 pt-8 flex flex-col md:flex-row justify-between items-center">
                    <p className="text-gray-300 text-sm">
                        © {currentYear} EduBridge. All rights reserved.
                    </p>
                    <p className="text-gray-300 text-sm mt-4 md:mt-0">
                        Built with ❤️ for rural education in Ethiopia
                    </p>
                </div>
            </div>
        </footer>
    )
}
