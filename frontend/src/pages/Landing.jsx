/**
 * Landing Page
 * Hero section, problem statement, solution, and footer.
 * Uses soft pastel gradient, white cards, clean typography.
 */
import { Link } from 'react-router-dom';
import Navbar from '../components/Navbar';
import Footer from '../components/Footer';
import Button from '../components/Button';

export default function Landing() {
  return (
    <div className="min-h-screen flex flex-col gradient-bg">
      <Navbar variant="landing" />

      {/* Hero Section */}
      <section className="flex-1 flex items-center justify-center px-4 py-16 sm:py-24">
        <div className="max-w-3xl mx-auto text-center">
          <h1 className="text-4xl sm:text-5xl font-bold text-gray-900 mb-6 leading-tight">
            Turn Meeting Notes Into Action Items
          </h1>
          <p className="text-lg text-gray-600 mb-10 max-w-2xl mx-auto">
            Paste your meeting notes and let Meet2Task extract tasks, assignees, and deadlines automatically.
          </p>
          <div className="flex justify-center">
            <Link to="/dashboard">
              <Button variant="primary" className="w-full sm:w-auto">
                Get started
              </Button>
            </Link>
          </div>
        </div>
      </section>

      {/* Problem & Solution Section */}
      <section id="how-it-works" className="px-4 py-16 sm:py-24">
        <div className="max-w-4xl mx-auto space-y-8">
          {/* About Section */}
          <div id="about" className="bg-white rounded-xl shadow-soft p-8 border border-gray-100 scroll-mt-24">
            <h2 className="text-2xl font-semibold text-gray-900 mb-4">About</h2>
            <p className="text-gray-600 leading-relaxed">
              Meet2Task helps teams turn meeting notes into actionable tasks. 
              Our tool automatically identifies what needs to be done, who is responsible, and when it&apos;s due.
            </p>
          </div>

          {/* Problem Statement */}
          <div className="bg-white rounded-xl shadow-soft p-8 border border-gray-100">
            <h2 className="text-2xl font-semibold text-gray-900 mb-4">The Problem</h2>
            <p className="text-gray-600 leading-relaxed">
              Meetings generate valuable insights and action items, but they often get lost in lengthy notes. 
              Manually extracting tasks, owners, and deadlines is time-consuming and error-prone.
            </p>
          </div>

          {/* Solution and Expected Outcome */}
          <div className="bg-white rounded-xl shadow-soft p-8 border border-gray-100">
            <h2 className="text-2xl font-semibold text-gray-900 mb-4">Solution & Expected Outcome</h2>
            <p className="text-gray-600 leading-relaxed">
              Meet2Task uses smart extraction to automatically identify action items, responsible persons, 
              and deadlines from your meeting notes. Save time and ensure nothing falls through the cracks.
            </p>
          </div>

          {/* Contact Section */}
          <div id="contact" className="bg-white rounded-xl shadow-soft p-8 border border-gray-100 scroll-mt-24">
            <h2 className="text-2xl font-semibold text-gray-900 mb-4">Contact</h2>
            <p className="text-gray-600 leading-relaxed">
              Have questions or feedback? Reach out to us at contact@meet2task.com.
            </p>
          </div>
        </div>
      </section>

      <Footer />
    </div>
  );
}
