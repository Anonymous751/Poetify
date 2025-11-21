"use client";

export default function Button({ children, variant = "solid", onClick }) {
  const baseClasses =
    "px-6 py-3 rounded-lg font-semibold transition-colors duration-300";

  const variants = {
    solid:
      "bg-primary text-primary border border-primary dark:text-primary-dark hover-bg-accent dark:hover-bg-accent hover:text-white",

    outline:
      "border border-primary dark:border-primary-dark text-primary dark:text-primary-dark hover-bg-accent dark:hover-bg-accent hover:text-white",
  };

  return (
    <button onClick={onClick} className={`${baseClasses} ${variants[variant]}`}>
      {children}
    </button>
  );
}
