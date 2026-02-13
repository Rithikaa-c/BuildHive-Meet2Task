/**
 * Reusable Button component.
 * Supports primary, secondary, and subtle variants.
 */
export default function Button({
  children,
  variant = 'primary',
  type = 'button',
  onClick,
  disabled = false,
  className = '',
  as: Component = 'button',
  to,
  ...props
}) {
  const baseStyles =
    'inline-flex items-center justify-center px-5 py-2.5 rounded-lg font-medium transition-colors focus:outline-none focus:ring-2 focus:ring-primary-500 focus:ring-offset-2 disabled:opacity-50 disabled:cursor-not-allowed';

  const variants = {
    primary: 'bg-primary-600 text-white hover:bg-primary-700 shadow-card',
    secondary: 'bg-white text-primary-600 border border-primary-200 hover:bg-primary-50',
    subtle: 'bg-gray-100 text-gray-700 hover:bg-gray-200',
  };

  const combinedClassName = `${baseStyles} ${variants[variant]} ${className}`;

  if (Component === 'a' || to) {
    return (
      <a href={to} className={combinedClassName} {...props}>
        {children}
      </a>
    );
  }

  return (
    <button type={type} onClick={onClick} disabled={disabled} className={combinedClassName} {...props}>
      {children}
    </button>
  );
}
