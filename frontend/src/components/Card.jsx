/**
 * Reusable Card component.
 * White rounded card with subtle shadow - matches landing page reference style.
 */
export default function Card({ children, className = '', padding = true }) {
  return (
    <div
      className={`bg-white rounded-xl shadow-soft border border-gray-100 overflow-hidden ${
        padding ? 'p-6' : ''
      } ${className}`}
    >
      {children}
    </div>
  );
}
