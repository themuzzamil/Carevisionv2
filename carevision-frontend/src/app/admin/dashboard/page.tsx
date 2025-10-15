"use client";
import { useState } from "react";
import Sidebar from "@/components/Sidebar";

export default function AdminDashboard() {
  const [name, setName] = useState("");
  const [specialization, setSpec] = useState("");
  const [contact, setContact] = useState("");
  const [email, setEmail] = useState("");
  const [response, setResponse] = useState("");

  const addDoctor = async () => {
    const form = new FormData();
    form.append("name", name);
    form.append("specialization", specialization);
    form.append("contact_number", contact);
    form.append("email", email);

    const res = await fetch("http://127.0.0.1:8000/admin/add_doctor", {
      method: "POST",
      body: form,
    });
    setResponse(JSON.stringify(await res.json(), null, 2));
  };

  return (
    <div className="flex gap-8">
      <Sidebar role="admin" />
      <div className="flex-1">
        <h1 className="text-3xl font-semibold text-blue-700 mb-4">
          Admin Dashboard
        </h1>
        <div className="grid grid-cols-2 gap-3 max-w-xl">
          <input
            placeholder="Doctor Name"
            onChange={(e) => setName(e.target.value)}
            className="border p-2 rounded"
          />
          <input
            placeholder="Specialization"
            onChange={(e) => setSpec(e.target.value)}
            className="border p-2 rounded"
          />
          <input
            placeholder="Contact Number"
            onChange={(e) => setContact(e.target.value)}
            className="border p-2 rounded"
          />
          <input
            placeholder="Email"
            onChange={(e) => setEmail(e.target.value)}
            className="border p-2 rounded"
          />
        </div>
        <button
          onClick={addDoctor}
          className="mt-4 bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
        >
          Add Doctor
        </button>
        {response && (
          <pre className="mt-6 bg-gray-100 p-4 rounded text-sm">{response}</pre>
        )}
      </div>
    </div>
  );
}
