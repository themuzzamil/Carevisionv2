import Link from "next/link";

export default function HomePage() {
  return (
    <section className="text-center mt-20">
      <h1 className="text-5xl font-bold text-blue-700 mb-4">CareVision</h1>
      <p className="text-lg text-gray-600 mb-8">
        Smart AI-driven healthcare management and diagnostics assistant.
      </p>
      <Link
        href="/login"
        className="bg-blue-600 text-white px-8 py-3 rounded-lg shadow hover:bg-blue-700 transition"
      >
        Login to Continue
      </Link>
    </section>
  );
}
