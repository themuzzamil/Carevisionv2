"use client";
import { useEffect, useState } from "react";

export default function DoctorDashboard() {
  const [patientId, setPatientId] = useState("");
  const [doctorId, setDoctorId] = useState("");
  const [notes, setNotes] = useState("");
  const [recommendations, setRecommendations] = useState("");
  const [futurePlan, setFuturePlan] = useState("");
  const [response, setResponse] = useState("");
  const [followupId, setFollowupId] = useState("");
  const [followupsData, setFollowupsData] = useState<any | null>(null);
  const [reportsData, setReportsData] = useState<any | null>(null);
  const [error, setError] = useState("");

  const handleAddFollowup = async () => {
    const form = new FormData();
    form.append("patient_id", patientId);
    form.append("doctor_id", doctorId);
    form.append("notes", notes);
    form.append("recommendations", recommendations);
    form.append("future_plan", futurePlan);

    const res = await fetch("http://127.0.0.1:8000/doctor/add_followup", {
      method: "POST",
      body: form,
    });
    const data = await res.json();
    setResponse(JSON.stringify(data, null, 2));
  };

  const handleViewFollowups = async () => {
    try {
      setError("");
      setFollowupsData(null);
      const res = await fetch(
        `http://127.0.0.1:8000/doctor/view_followups/${patientId}`
      );
      const data = await res.json();
      if (!res.ok) throw new Error(data?.detail || "Unable to fetch follow-ups");
      if (followupId) {
        data.records = (data.records || []).filter(
          (r: any) => String(r.followup?.id) === String(followupId)
        );
      }
      setFollowupsData(data);
    } catch (e: any) {
      setError(e.message || "Error fetching follow-ups");
    }
  };

  const handleViewReports = async () => {
    try {
      setError("");
      setReportsData(null);
      const res = await fetch(
        `http://127.0.0.1:8000/doctor/view_patient_reports/${patientId}`
      );
      const data = await res.json();
      if (!res.ok) throw new Error(data?.detail || "Unable to fetch reports");
      setReportsData(data);
    } catch (e: any) {
      setError(e.message || "Error fetching reports");
    }
  };

  return (
    <div className="max-w-2xl mx-auto">
      <h1 className="text-2xl font-semibold mb-4 text-blue-700">
        Doctor Dashboard
      </h1>
      <div className="space-y-3">
        <input
          placeholder="Patient ID"
          onChange={(e) => setPatientId(e.target.value)}
          className="border p-2 w-full rounded"
        />
        <input
          placeholder="Doctor ID"
          onChange={(e) => setDoctorId(e.target.value)}
          className="border p-2 w-full rounded"
        />
        <textarea
          placeholder="Notes"
          onChange={(e) => setNotes(e.target.value)}
          className="border p-2 w-full rounded"
        />
        <textarea
          placeholder="Recommendations"
          onChange={(e) => setRecommendations(e.target.value)}
          className="border p-2 w-full rounded"
        />
        <textarea
          placeholder="Future Plan"
          onChange={(e) => setFuturePlan(e.target.value)}
          className="border p-2 w-full rounded"
        />
        <button
          onClick={handleAddFollowup}
          className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
        >
          Add Follow-up
        </button>
      </div>

      <div className="mt-8 space-y-3">
        <h2 className="text-xl font-semibold">View Patient History</h2>
        <input
          placeholder="Optional Follow-up ID to filter"
          onChange={(e) => setFollowupId(e.target.value)}
          className="border p-2 w-full rounded"
        />
        <div className="flex gap-2">
          <button
            onClick={handleViewFollowups}
            className="bg-gray-700 text-white px-4 py-2 rounded hover:bg-gray-800"
          >
            View Previous Follow-ups
          </button>
          <button
            onClick={handleViewReports}
            className="bg-gray-700 text-white px-4 py-2 rounded hover:bg-gray-800"
          >
            View Patient Reports
          </button>
        </div>

        {error && <div className="text-red-600 text-sm">{error}</div>}

        {followupsData && (
          <div className="mt-4">
            <h3 className="font-semibold text-lg">Previous Follow-ups</h3>
            <ul className="divide-y">
              {followupsData.records?.map((r: any) => (
                <li key={r.followup?.id} className="py-3">
                  <div className="text-sm text-gray-700">
                    ID: {r.followup?.id}
                  </div>
                  <div className="text-sm">Notes: {r.followup?.notes}</div>
                  <div className="text-sm">
                    Recommendations: {r.followup?.recommendations}
                  </div>
                  <div className="text-sm">
                    Future Plan: {r.followup?.future_plan}
                  </div>
                  <div className="text-sm mt-1">
                    <span className="font-medium">AI Summary:</span>{" "}
                    {r.ai_summary}
                  </div>
                </li>
              ))}
            </ul>
          </div>
        )}

        {reportsData && (
          <div className="mt-4">
            <h3 className="font-semibold text-lg">AI Generated Reports</h3>
            <ul className="list-disc pl-5">
              {(reportsData.reports || []).map((rep: any, idx: number) => (
                <li key={idx} className="text-sm break-all">
                  {rep.report_url ? (
                    <a
                      href={rep.report_url}
                      target="_blank"
                      rel="noreferrer"
                      className="text-blue-600 underline"
                    >
                      {rep.report_url}
                    </a>
                  ) : (
                    <span>{JSON.stringify(rep)}</span>
                  )}
                </li>
              ))}
            </ul>
          </div>
        )}
      </div>

      {response && (
        <pre className="mt-6 bg-gray-100 p-4 rounded text-sm">{response}</pre>
      )}
    </div>
  );
}
