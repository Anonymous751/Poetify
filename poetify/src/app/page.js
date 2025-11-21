"use client";

import { useState } from "react";
import Link from "next/link";
import Button from "./components/ui/Button"; // your Button component
import { Card } from "./components/ui/Card"; // your Card component
import { Modal } from "./components/ui/Model"; // your Modal component

const trendingPoems = [
  { id: 1, title: "ਪਿਆਰ ਦੇ ਸ਼ਬਦ", author: "ਅਮਨ" },
  { id: 2, title: "ਦਿਲ ਦੀ ਗੱਲ", author: "ਗੁਰਪ੍ਰੀਤ" },
  { id: 3, title: "ਦਰਦ ਭਰੀਆਂ ਯਾਦਾਂ", author: "ਸਿਮਰਨ" },
];

const categories = [
  "Love",
  "Pain",
  "Ghazal",
  "Sad",
  "Romantic",
  "Shayari",
  "Life",
];

export default function HomePage() {
  const [modalOpen, setModalOpen] = useState(false);

  return (
    <div className="min-h-screen bg-primary dark:bg-primary-dark transition-colors duration-500">
      {/* ===== HERO ===== */}
      <header className="relative overflow-hidden">
        <div className="absolute inset-0 pointer-events-none">
          {/* subtle decorative circles (pure CSS using existing colors) */}
          <div
            className="absolute -left-40 -top-20 w-96 h-96 rounded-full opacity-20"
            style={{
              background:
                "radial-gradient(circle at 20% 20%, var(--color-text), transparent 40%)",
            }}
          />
          <div
            className="absolute -right-40 -bottom-20 w-96 h-96 rounded-full opacity-12"
            style={{
              background:
                "radial-gradient(circle at 80% 80%, var(--color-hover), transparent 40%)",
            }}
          />
        </div>

        <div className="container mx-auto px-6 py-28 relative z-10">
          <div className="max-w-5xl mx-auto text-center">
            <h1 className="text-5xl md:text-7xl font-extrabold leading-tight mb-6 animate-float">
              <span className="text-primary dark:text-primary-dark">
                ਸ਼ਬਦਾਂ ਵਿੱਚ ਜਿੰਦ ਵੱਸਦੀ ਹੈ
              </span>
            </h1>

            <p className="text-lg md:text-xl text-secondary dark:text-secondary-dark max-w-3xl mx-auto mb-8 animate-fade">
              Poetify — a calm, minimal home for Punjabi poetry. Read, write and
              share your heart with the world.
            </p>

            <div className="flex items-center justify-center gap-4 animate-pop">
              <Link href="/explore" className="inline-block">
                <Button variant="solid">Read Poetry</Button>
              </Link>

              <button
                onClick={() => setModalOpen(true)}
                className="inline-block focus-accent"
                aria-label="Start Writing"
              >
                <Button variant="outline">Start Writing</Button>
              </button>
            </div>
          </div>

          {/* small hero cards row */}
          <div className="mt-12 grid grid-cols-1 sm:grid-cols-3 gap-6 max-w-4xl mx-auto">
            <div className="p-4 rounded-xl glass card-shadow transition transform hover:-translate-y-1">
              <h4 className="text-lg font-semibold text-primary dark:text-primary-dark">
                Daily Cue
              </h4>
              <p className="text-secondary dark:text-secondary-dark mt-2">
                A short prompt to start your poem today.
              </p>
            </div>

            <div className="p-4 rounded-xl glass card-shadow transition transform hover:-translate-y-1">
              <h4 className="text-lg font-semibold text-primary dark:text-primary-dark">
                Top Poets
              </h4>
              <p className="text-secondary dark:text-secondary-dark mt-2">
                Discover poets who capture hearts.
              </p>
            </div>

            <div className="p-4 rounded-xl glass card-shadow transition transform hover:-translate-y-1">
              <h4 className="text-lg font-semibold text-primary dark:text-primary-dark">
                Audio Verse
              </h4>
              <p className="text-secondary dark:text-secondary-dark mt-2">
                Listen to spoken word recordings from creators.
              </p>
            </div>
          </div>
        </div>
      </header>

      {/* ===== TRENDING ===== */}
      <section className="container mx-auto px-6 py-16">
        <div className="flex items-center justify-between mb-8">
          <h2 className="text-3xl font-bold text-primary dark:text-primary-dark">
            Trending Poems
          </h2>
          <Link
            href="/explore"
            className="text-primary dark:text-primary-dark hover:underline"
          >
            View All →
          </Link>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {trendingPoems.map((p, i) => (
            <article key={p.id} className="animate-cardFadeUp">
              <Card title={p.title} description={`by ${p.author}`} />
            </article>
          ))}
        </div>
      </section>

      {/* ===== CATEGORY SLIDER (GLASS) ===== */}
      <section className="container mx-auto px-6 py-12">
        <h3 className="text-2xl font-bold text-primary dark:text-primary-dark mb-4">
          Browse Categories
        </h3>
        <div className="flex gap-4 overflow-x-auto py-4 scrollbar-hide">
          {categories.map((cat) => (
            <button
              key={cat}
              className="px-6 py-3 rounded-full border border-primary dark:border-primary-dark text-primary dark:text-primary-dark font-semibold glass transition transform hover:-translate-y-1"
            >
              {cat}
            </button>
          ))}
        </div>
      </section>

      {/* ===== FEATURED POETS ===== */}
      <section className="container mx-auto px-6 py-12">
        <h3 className="text-2xl font-bold text-primary dark:text-primary-dark mb-6">
          Featured Poets
        </h3>
        <div className="grid md:grid-cols-3 gap-6">
          {[
            { name: "Harnoor", line: "ਲਫ਼ਜ਼ਾਂ ਵਿੱਚ ਖਾਮੋਸ਼ੀਆਂ ਬੁਣਦਾ ਹੈ" },
            { name: "Simar", line: "ਦਰਦ ਨੂੰ ਕਵਿਤਾ ਬਣਾਉਣ ਵਾਲੀ" },
            { name: "Jashan", line: "ਮੋਹੱਬਤ ਦੀਆਂ ਰੂਹਾਨੀ ਲਕਿਰਾਂ ਲਿਖਦਾ ਹੈ" },
          ].map((p, idx) => (
            <div
              key={idx}
              className="p-6 rounded-xl glass card-shadow transition hover:scale-[1.01]"
            >
              <h4 className="text-xl font-semibold text-primary dark:text-primary-dark">
                {p.name}
              </h4>
              <p className="mt-2 text-secondary dark:text-secondary-dark">
                {p.line}
              </p>
              <Link
                href={`/user/${p.name.toLowerCase()}`}
                className="inline-block mt-4 text-sm text-primary dark:text-primary-dark hover:underline"
              >
                View Poems →
              </Link>
            </div>
          ))}
        </div>
      </section>

      {/* ===== SPOTLIGHT POEM ===== */}
      <section className="container mx-auto px-6 py-12">
        <h3 className="text-2xl font-bold text-primary dark:text-primary-dark mb-6">
          Spotlight Poem
        </h3>

        <div className="max-w-3xl mx-auto p-6 rounded-xl glass card-shadow transition">
          <h4 className="text-2xl font-semibold text-primary dark:text-primary-dark">
            “ਅਧੂਰੀ ਮੁਹੱਬਤ”
          </h4>
          <p className="mt-4 text-secondary dark:text-secondary-dark leading-relaxed">
            ਕਈ ਵਾਰੀ ਇਸ਼ਕ ਪੂਰਾ ਨਹੀਂ ਹੁੰਦਾ, ਪਰ ਉਸ ਦੀ ਖੁਸ਼ਬੂ ਜ਼ਿੰਦਗੀ ਭਰ ਸਾਥ ਰਹਿੰਦੀ
            ਹੈ…
          </p>
          <p className="mt-4 text-sm text-primary dark:text-primary-dark">
            — Anonymous
          </p>
        </div>
      </section>

      {/* ===== TESTIMONIALS ===== */}
      <section className="container mx-auto px-6 py-12">
        <h3 className="text-2xl font-bold text-primary dark:text-primary-dark mb-6 text-center">
          Writers Love Poetify
        </h3>

        <div className="grid md:grid-cols-2 gap-6 max-w-4xl mx-auto">
          <blockquote className="p-6 rounded-xl glass card-shadow">
            <p className="text-lg italic text-secondary dark:text-secondary-dark">
              “Poetify ਨੇ ਮੇਰੇ ਅੰਦਰ ਛੁਪੇ ਕਵੀ ਨੂੰ ਜਗਾਇਆ।”
            </p>
            <footer className="mt-4 font-semibold text-primary dark:text-primary-dark">
              — Amandeep
            </footer>
          </blockquote>

          <blockquote className="p-6 rounded-xl glass card-shadow">
            <p className="text-lg italic text-secondary dark:text-secondary-dark">
              “I finally found a platform dedicated to Punjabi poetry.”
            </p>
            <footer className="mt-4 font-semibold text-primary dark:text-primary-dark">
              — Mehar
            </footer>
          </blockquote>
        </div>
      </section>

      {/* ===== JOIN CTA ===== */}
      <section className="container mx-auto px-6 py-16 text-center">
        <h3 className="text-2xl font-bold text-primary dark:text-primary-dark">
          Join the Poetify Family
        </h3>
        <p className="mt-3 text-secondary dark:text-secondary-dark max-w-xl mx-auto">
          Write your first poem, share your feelings, and inspire thousands.
        </p>

        <div className="mt-6 flex items-center justify-center gap-4">
          <Link href="/register">
            <Button variant="solid">Join Now</Button>
          </Link>
          <Link href="/explore">
            <Button variant="outline">Explore Poems</Button>
          </Link>
        </div>
      </section>

      {/* ===== WRITING MODAL (uses your Modal component) ===== */}
      <Modal
        isOpen={modalOpen}
        onClose={() => setModalOpen(false)}
        title="Start Writing"
      >
        <textarea
          placeholder="Start writing..."
          className="w-full h-40 p-4 rounded-lg border border-primary dark:border-primary-dark bg-primary dark:bg-primary-dark text-primary dark:text-primary-dark focus:outline-none focus:border-accent dark:focus:border-accent-dark transition"
        />
        <div className="mt-4 flex justify-end gap-3">
          <Button variant="outline" onClick={() => setModalOpen(false)}>
            Cancel
          </Button>
          <Button variant="solid">Save</Button>
        </div>
      </Modal>

      {/* ===== FOOTER ===== */}
      <footer className="py-10 text-center text-secondary dark:text-secondary-dark">
        © {new Date().getFullYear()} Poetify — Crafted with ❤️
      </footer>
    </div>
  );
}
