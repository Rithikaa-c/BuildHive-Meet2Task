/**
 * Reusable Footer component.
 * Simple copyright footer used on landing page.
 */
export default function Footer() {
  return (
    <footer className="bg-white/60 border-t border-gray-100 py-8 mt-auto">
      <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 text-center text-gray-500 text-sm">
        © {new Date().getFullYear()} Meet2Task. All rights reserved.
      </div>
    </footer>
  );
}
