/**
 * Reusable Navbar component.
 * Used across Landing, Login, Sign Up, and Dashboard pages.
 * Contains app name, navigation links, and auth buttons.
 */
import { Link } from 'react-router-dom';

export default function Navbar({ variant = 'landing' }) {
  const isLanding = variant === 'landing';

  return (
    <nav className="bg-white/80 backdrop-blur-sm border-b border-gray-100 shadow-soft sticky top-0 z-50">
      <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-16">
          {/* App name / Logo */}
          <Link to="/" className="text-xl font-semibold text-gray-800 hover:text-primary-600 transition-colors">
            Meet2Task
          </Link>

          {/* Navigation links - show on landing only */}
          {isLanding && (
            <div className="hidden md:flex items-center gap-8">
              <Link to="/" className="text-gray-600 hover:text-primary-600 transition-colors">
                Home
              </Link>
              <a href="#about" className="text-gray-600 hover:text-primary-600 transition-colors">
                About
              </a>
              <a href="#contact" className="text-gray-600 hover:text-primary-600 transition-colors">
                Contact
              </a>
            </div>
          )}

          {/* Auth buttons */}
          <div className="flex items-center gap-3">
            {isLanding ? (
              <>
                <Link
                  to="/login"
                  className="text-gray-600 hover:text-primary-600 transition-colors font-medium"
                >
                  Login
                </Link>
                <Link
                  to="/signup"
                  className="bg-primary-600 text-white px-4 py-2 rounded-lg font-medium hover:bg-primary-700 transition-colors shadow-card"
                >
                  Sign Up
                </Link>
              </>
            ) : (
              <Link
                to="/dashboard"
                className="text-gray-600 hover:text-primary-600 transition-colors font-medium"
              >
                Dashboard
              </Link>
            )}
          </div>
        </div>
      </div>
    </nav>
  );
}
