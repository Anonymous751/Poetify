export function Card({ title, description }) {
  return (
    <div className="
      p-6 rounded-lg border border-primary dark:border-primary-dark
      bg-primary dark:bg-primary-dark text-primary dark:text-primary-dark
      shadow-sm hover:shadow-xl hover:scale-[1.02]
      transition-all duration-300
    ">
      <h3 className="text-xl font-bold">{title}</h3>
      <p className="mt-2 text-sm text-secondary dark:text-secondary-dark">
        {description}
      </p>
    </div>
  );
}
