"use client";

export function Input({ placeholder, type = "text", error, ...props }) {
  return (
    <input
      type={type}
      placeholder={placeholder}
      {...props}          // <-- spreads name, value, onChange, onBlur from Formik
      className={`
        w-full px-4 py-3 rounded-lg border
        bg-primary dark:bg-primary-dark
        text-primary dark:text-primary-dark
        transition-colors duration-300
        focus:outline-none
        ${error 
          ? "border-red-500 focus:ring-2 focus:ring-red-400" 
          : "border-primary focus:ring-2 focus:ring-teal-500 dark:focus:ring-teal-400"
        }
      `}
    />
  );
}
