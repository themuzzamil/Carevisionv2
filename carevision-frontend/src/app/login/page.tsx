"use client";
import { useState } from "react";
import { useRouter } from "next/navigation";

const USERS = {
  admin: { password: "admin123", role: "admin" },
  doctor: { password: "doctor123", role: "doctor" },
  management: { password: "manager123", role: "management" },
};

export default function LoginPage() {
  const router = useRouter();
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");

  const handleLogin = () => {
    const user = USERS[username as keyof typeof USERS];
    if (!user || user.password !== password) {
      setError("Invalid credentials");
      return;
    }
    localStorage.setItem("user", JSON.stringify({ username, role: user.role }));
    router.push(`/${user.role}/dashboard`);
  };

  return (
    <div className="max-w-md mx-auto mt-20 bg-white p-8 rounded-xl shadow-md">
      <h2 className="text-3xl font-bold text-center mb-6 text-blue-700">
        Login
      </h2>
      <input
        placeholder="Username"
        value={username}
        onChange={(e) => setUsername(e.target.value)}
        className="w-full p-3 border rounded mb-3"
      />
      <input
        type="password"
        placeholder="Password"
        value={password}
        onChange={(e) => setPassword(e.target.value)}
        className="w-full p-3 border rounded mb-3"
      />
      {error && <p className="text-red-500 mb-3">{error}</p>}
      <button
        onClick={handleLogin}
        className="w-full bg-blue-600 text-white py-2 rounded-lg hover:bg-blue-700 transition"
      >
        Login
      </button>
    </div>
  );
}
