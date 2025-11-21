"use client";

import { useContext, useState } from "react";
import { ThemeContext } from "../../context/ThemeContext";
import Link from "next/link";

export default function Navbar() {
  const [isOpen, setIsOpen] = useState(false);
  const { darkMode, setDarkMode } = useContext(ThemeContext);

  return (
    <nav className="bg-primary border-b border-primary transition-colors duration-300 px-6 py-4 flex justify-between items-center relative z-50">

      {/* -------- LOGO -------- */}
      <Link href="/">
        <div className="text-primary hover-accent font-bold text-2xl cursor-pointer">
          Poetify
        </div>
      </Link>

      {/* -------- DESKTOP MENU -------- */}
      <ul className="hidden md:flex space-x-8">
        <li>
          <Link href="/" className="text-primary hover-accent font-medium">
            Home
          </Link>
        </li>
        <li>
          <Link href="/explore" className="text-primary hover-accent font-medium">
            Explore
          </Link>
        </li>
        <li>
          <Link href="/login" className="text-primary hover-accent font-medium">
            Login
          </Link>
        </li>
        <li>
          <Link href="/register" className="text-primary hover-accent font-medium">
            Register
          </Link>
        </li>
      </ul>

      {/* -------- RIGHT SIDE -------- */}
      <div className="flex items-center space-x-4">

        {/* Theme Toggle */}
        <button
          onClick={() => setDarkMode(!darkMode)}
          className="text-primary hover-accent text-xl transition"
        >
          {darkMode ? "☀️" : "🌙"}
        </button>

        {/* Mobile Toggle */}
        <button
          className="md:hidden text-primary hover-accent transition"
          onClick={() => setIsOpen(!isOpen)}
        >
          <svg
            className="w-7 h-7"
            fill="none"
            stroke="currentColor"
            viewBox="0 0 24 24"
          >
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2"
              d="M4 6h16M4 12h16M4 18h16"
            />
          </svg>
        </button>

      </div>

      {/* -------- MOBILE MENU -------- */}
      <div
        className={`fixed inset-0 bg-primary transition-all duration-500 ease-in-out flex flex-col items-center justify-center
          ${isOpen ? "opacity-100 translate-y-0" : "opacity-0 -translate-y-full pointer-events-none"}
          z-40`}
      >
        <ul className="space-y-10 text-center">
          <li>
            <Link
              href="/"
              onClick={() => setIsOpen(false)}
              className="text-3xl text-primary hover-accent font-semibold"
            >
              Home
            </Link>
          </li>

          <li>
            <Link
              href="/explore"
              onClick={() => setIsOpen(false)}
              className="text-3xl text-primary hover-accent font-semibold"
            >
              Explore
            </Link>
          </li>

          <li>
            <Link
              href="/login"
              onClick={() => setIsOpen(false)}
              className="text-3xl text-primary hover-accent font-semibold"
            >
              Login
            </Link>
          </li>

          <li>
            <Link
              href="/register"
              onClick={() => setIsOpen(false)}
              className="text-3xl text-primary hover-accent font-semibold"
            >
              Register
            </Link>
          </li>
        </ul>
      </div>

    </nav>
  );
}
