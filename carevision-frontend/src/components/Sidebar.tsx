import Link from "next/link";

export default function Sidebar({ role }: { role: string }) {
  const links: Record<string, { name: string; href: string }[]> = {
    doctor: [{ name: "Dashboard", href: "/doctor/dashboard" }],
    management: [{ name: "Dashboard", href: "/management/dashboard" }],
    admin: [{ name: "Dashboard", href: "/admin/dashboard" }],
  };
  return (
    <aside className="w-64 bg-white rounded-xl shadow-md p-4 h-fit">
      <h2 className="text-lg font-bold mb-3 capitalize">{role} Panel</h2>
      <nav className="flex flex-col space-y-2">
        {links[role].map((l) => (
          <Link
            key={l.href}
            href={l.href}
            className="text-blue-600 hover:underline"
          >
            {l.name}
          </Link>
        ))}
      </nav>
    </aside>
  );
}
