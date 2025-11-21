"use client";

import { Roboto_Slab } from "next/font/google";
import "./styles/globals.css";
import Navbar from "./components/layout/Navbar";
import { ThemeProvider } from "./context/ThemeContext";

const robotoSlab = Roboto_Slab({
  subsets: ["latin"],
  weight: ["300", "400", "600", "700"],
  variable: "--font-roboto-slab",
});

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body className={`${robotoSlab.variable} font-sans bg-primary dark:bg-primary-dark transition-colors duration-300`}>
        {/* 1️⃣ Wrap everything in ThemeProvider */}
        <ThemeProvider>
          <Navbar />
          <main className="min-h-screen mt-8">{children}</main>
        </ThemeProvider>
      </body>
    </html>
  );
}
