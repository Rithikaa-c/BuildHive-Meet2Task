/**
 * Reusable Input component.
 * Styled for forms - rounded, subtle shadow, light background.
 */
export default function Input({
  type = 'text',
  label,
  id,
  value,
  onChange,
  placeholder,
  required = false,
  className = '',
  ...props
}) {
  return (
    <div className={className}>
      {label && (
        <label htmlFor={id} className="block text-sm font-medium text-gray-700 mb-1.5">
          {label}
          {required && <span className="text-red-500 ml-0.5">*</span>}
        </label>
      )}
      <input
        type={type}
        id={id}
        value={value}
        onChange={onChange}
        placeholder={placeholder}
        required={required}
        className="w-full px-4 py-2.5 rounded-lg border border-gray-200 bg-white shadow-card focus:ring-2 focus:ring-primary-500 focus:border-primary-500 transition-shadow outline-none"
        {...props}
      />
    </div>
  );
}
