"use client";
import { useState } from "react";
import Sidebar from "@/components/Sidebar";

export default function ManagementDashboard() {
  const [name, setName] = useState("");
  const [age, setAge] = useState("");
  const [gender, setGender] = useState("male");
  const [contact, setContact] = useState("");
  const [address, setAddress] = useState("");
  const [patientId, setPatientId] = useState("");
  const [files, setFiles] = useState<FileList | null>(null);
  const [response, setResponse] = useState("");

  const addPatient = async () => {
    const form = new FormData();
    form.append("name", name);
    form.append("age", age);
    form.append("gender", gender);
    form.append("contact_number", contact);
    form.append("address", address);

    const res = await fetch("http://127.0.0.1:8000/management/add_patient", {
      method: "POST",
      body: form,
    });
    setResponse(JSON.stringify(await res.json(), null, 2));
  };

  const uploadReports = async () => {
    if (!files) return;
    for (const file of Array.from(files)) {
      const form = new FormData();
      form.append("patient_id", patientId);
      form.append("report_type", "General");
      form.append("file", file);

      const res = await fetch(
        "http://127.0.0.1:8000/management/upload_report",
        {
          method: "POST",
          body: form,
        }
      );
      setResponse(JSON.stringify(await res.json(), null, 2));
    }
  };

  return (
    <div className="flex gap-8">
      <Sidebar role="management" />
      <div className="flex-1">
        <h1 className="text-3xl font-semibold text-blue-700 mb-4">
          Management Dashboard
        </h1>

        <h2 className="text-xl font-semibold mb-2">Add Patient</h2>
        <div className="grid grid-cols-2 gap-3 max-w-2xl">
          <input
            placeholder="Name"
            onChange={(e) => setName(e.target.value)}
            className="border p-2 rounded"
          />
          <input
            placeholder="Age"
            onChange={(e) => setAge(e.target.value)}
            className="border p-2 rounded"
          />
          <select
            onChange={(e) => setGender(e.target.value)}
            className="border p-2 rounded"
          >
            <option value="male">Male</option>
            <option value="female">Female</option>
          </select>
          <input
            placeholder="Contact"
            onChange={(e) => setContact(e.target.value)}
            className="border p-2 rounded"
          />
          <input
            placeholder="Address"
            onChange={(e) => setAddress(e.target.value)}
            className="border p-2 rounded col-span-2"
          />
        </div>
        <button
          onClick={addPatient}
          className="mt-4 bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
        >
          Add Patient
        </button>

        <h2 className="text-xl font-semibold mt-8 mb-2">Upload Reports</h2>
        <input
          type="text"
          placeholder="Patient ID"
          onChange={(e) => setPatientId(e.target.value)}
          className="border p-2 rounded mb-2 w-full max-w-sm"
        />
        <input
          type="file"
          multiple
          onChange={(e) => setFiles(e.target.files)}
          className="mb-4"
        />
        <button
          onClick={uploadReports}
          className="bg-green-600 text-white px-4 py-2 rounded hover:bg-green-700"
        >
          Upload Reports
        </button>

        {response && (
          <pre className="mt-6 bg-gray-100 p-4 rounded text-sm">{response}</pre>
        )}
      </div>
    </div>
  );
}
