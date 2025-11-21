"use client";

import { useState, useEffect } from "react";
import { Input } from "../components/ui/Input";
import { Card } from "../components/ui/Card";

export default function ExplorePage() {
  const [poems, setPoems] = useState([]);
  const [loading, setLoading] = useState(true);
  const [selectedCategory, setSelectedCategory] = useState("All");
  const [search, setSearch] = useState("");

  const categories = [
    "Love",
    "Sad",
    "Ghazal",
    "Romantic",
    "Life",
    "Pain",
    "Motivation",
  ];

  // ----------------- FETCH POEMS -----------------
  useEffect(() => {
    async function fetchPoems() {
      try {
        const res = await fetch("http://localhost:8000/api/poems/get-poems/");
        const data = await res.json();
        setPoems(data); // data = [{id, title, category}]
      } catch (err) {
        console.error("Failed to fetch poems", err);
      } finally {
        setLoading(false);
      }
    }

    fetchPoems();
  }, []);

  // ----------------- FILTER POEMS -----------------
  const filtered = poems.filter((p) => {
    const matchCat = selectedCategory === "All" || p.category === selectedCategory;
    const matchSearch = p.title.toLowerCase().includes(search.toLowerCase());
    return matchCat && matchSearch;
  });

  return (
    <div className="min-h-screen bg-primary dark:bg-primary-dark transition-colors duration-300 px-6 py-10">

      <h1 className="text-3xl font-bold text-primary dark:text-primary-dark mb-8 text-center">
        🔍 Explore Poetry
      </h1>

      {/* Search Input */}
      <div className="max-w-xl mx-auto mb-8">
        <Input
          placeholder="Search poems..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
        />
      </div>

      {/* Category Filters */}
      <div className="flex flex-wrap justify-center gap-3 mb-12">
        {["All", ...categories].map((cat) => (
          <button
            key={cat}
            onClick={() => setSelectedCategory(cat)}
            className={`
              px-4 py-2 rounded-full border text-sm font-medium transition-all duration-300
              hover:scale-105 active:scale-95
              ${selectedCategory === cat
                ? "bg-accent text-white hover-bg-accent"
                : "border-primary text-primary hover-bg-accent dark:border-primary-dark dark:text-primary-dark"}
            `}
          >
            {cat}
          </button>
        ))}
      </div>

      {/* Loading */}
      {loading && (
        <p className="text-center text-secondary dark:text-secondary-dark">
          Loading poems...
        </p>
      )}

      {/* Poetry Cards Grid */}
      {!loading && filtered.length > 0 && (
        <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-6">
          {filtered.map((poem) => (
            <div
              key={poem.id}
              className="animate-[fadeIn_0.4s_ease] shadow-sm hover:shadow-lg transition-all duration-300 rounded-lg"
            >
              <Card title={poem.title} description={`Category: ${poem.category}`} />
            </div>
          ))}
        </div>
      )}

      {/* Empty State */}
      {!loading && filtered.length === 0 && (
        <p className="text-center text-secondary dark:text-secondary-dark mt-10">
          No poems found.
        </p>
      )}
    </div>
  );
}
