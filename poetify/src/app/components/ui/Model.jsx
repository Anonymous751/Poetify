"use client";

import { useEffect } from "react";

export function Modal({ isOpen, onClose, title, children }) {
  useEffect(() => {
    document.body.style.overflow = isOpen ? "hidden" : "auto";
  }, [isOpen]);

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/50">
      <div className="bg-primary dark:bg-primary-dark rounded-lg shadow-lg max-w-md w-full p-6 relative transition-colors duration-300">
        <button
          onClick={onClose}
          className="absolute top-3 right-3 text-primary dark:text-primary-dark hover:text-accent dark:hover:text-accent-dark font-bold text-xl"
        >
          &times;
        </button>
        {title && <h2 className="text-2xl font-bold mb-4 text-primary dark:text-primary-dark">{title}</h2>}
        {children}
      </div>
    </div>
  );
}
