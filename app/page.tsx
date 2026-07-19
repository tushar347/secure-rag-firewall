"use client";

import { useEffect, useState } from "react";
import { Navbar } from "@/components/ui/navbar";
import { Sidebar } from "@/components/ui/sidebar";

const highlights = [
  "Prompt-injection resistant analysis",
  "Multimodal OCR and evidence grounding",
  "Bangladesh-focused verification workflows",
];

const metrics = [
  { label: "Evidence Sources", value: "120+" },
  { label: "OCR Accuracy", value: "94%" },
  { label: "Policy Coverage", value: "24/7" },
];

const activities = [
  { title: "Claim Review", value: "18 pending", tone: "text-[#006A4E]" },
  { title: "Injection Flags", value: "3 active", tone: "text-[#F42A41]" },
  { title: "Provenance Logs", value: "92 verified", tone: "text-slate-700" },
];

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://127.0.0.1:8000";

type EndpointState = {
  loading: boolean;
  error?: string;
  data?: unknown;
};

export default function Home() {
  const [healthStatus, setHealthStatus] = useState<EndpointState>({ loading: true });
  const [mockStatus, setMockStatus] = useState<EndpointState>({ loading: false });

  useEffect(() => {
    const fetchHealth = async () => {
      try {
        const response = await fetch(`${API_BASE_URL}/health`);
        const json = await response.json();
        setHealthStatus({ loading: false, data: json });
      } catch (error) {
        setHealthStatus({
          loading: false,
          error: error instanceof Error ? error.message : "Unknown error",
        });
      }
    };

    fetchHealth();
  }, []);

  const runMockFlow = async () => {
    setMockStatus({ loading: true });
    try {
      const [verifyRes, uploadRes, historyRes, sourcesRes] = await Promise.all([
        fetch(`${API_BASE_URL}/verify`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ claim: "Example claim" }),
        }),
        fetch(`${API_BASE_URL}/upload`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ filename: "sample.pdf" }),
        }),
        fetch(`${API_BASE_URL}/history`),
        fetch(`${API_BASE_URL}/sources`),
      ]);

      const [verifyData, uploadData, historyData, sourcesData] = await Promise.all([
        verifyRes.json(),
        uploadRes.json(),
        historyRes.json(),
        sourcesRes.json(),
      ]);

      setMockStatus({
        loading: false,
        data: {
          verify: verifyData,
          upload: uploadData,
          history: historyData,
          sources: sourcesData,
        },
      });
    } catch (error) {
      setMockStatus({
        loading: false,
        error: error instanceof Error ? error.message : "Unknown error",
      });
    }
  };

  return (
    <div className="min-h-screen bg-[linear-gradient(135deg,#ffffff_0%,#f9fffc_58%,#f7f7f7_100%)] text-slate-900">
      <div className="flex min-h-screen flex-col lg:flex-row">
        <Sidebar />
        <div className="flex-1">
          <Navbar />
          <main className="mx-auto flex max-w-6xl flex-col gap-8 px-4 py-8 sm:px-6 md:px-8 lg:px-10">
            <section className="overflow-hidden rounded-[2rem] border border-emerald-100 bg-white/80 p-8 shadow-[0_20px_80px_rgba(0,0,0,0.06)] backdrop-blur md:p-12">
              <div className="grid gap-10 lg:grid-cols-[1.2fr_0.8fr] lg:items-center">
                <div className="space-y-6">
                  <div className="inline-flex items-center gap-2 rounded-full border border-[#006A4E]/20 bg-[#006A4E]/10 px-3 py-1 text-sm font-medium text-[#006A4E]">
                    <span className="h-2.5 w-2.5 rounded-full bg-[#F42A41]" />
                    Research Prototype • Secure RAG Firewall
                  </div>
                  <div className="space-y-4">
                    <h1 className="max-w-3xl text-4xl font-semibold leading-tight tracking-tight text-slate-950 sm:text-5xl">
                      Prompt-injection-resistant fact-checking for Bangladesh’s digital information landscape.
                    </h1>
                    <p className="max-w-2xl text-lg leading-8 text-slate-600">
                      Grounded evidence review, OCR-driven multimodal intake, and provenance-aware reasoning designed for high-trust public communication.
                    </p>
                  </div>
                  <div className="flex flex-wrap gap-3">
                    <button
                      type="button"
                      onClick={runMockFlow}
                      className="inline-flex items-center rounded-full bg-[#006A4E] px-5 py-3 text-sm font-semibold text-white shadow-[0_14px_34px_rgba(0,106,78,0.2)] transition hover:bg-[#00523e]"
                    >
                      {mockStatus.loading ? "Calling backend…" : "Run mock API flow"}
                    </button>
                    <a
                      href="#evidence"
                      className="inline-flex items-center rounded-full border border-slate-300 bg-white px-5 py-3 text-sm font-semibold text-slate-700 transition hover:border-[#006A4E]/30 hover:text-[#006A4E]"
                    >
                      Explore Evidence
                    </a>
                  </div>
                </div>
                <div className="rounded-[1.5rem] border border-emerald-100 bg-gradient-to-br from-[#006A4E] via-[#0a7b5a] to-[#F42A41] p-6 text-white shadow-[0_20px_65px_rgba(0,0,0,0.12)]">
                  <p className="text-sm font-semibold uppercase tracking-[0.32em] text-emerald-50/90">
                    Active Defense
                  </p>
                  <div className="mt-5 space-y-4">
                    {highlights.map((item) => (
                      <div key={item} className="rounded-2xl border border-white/20 bg-white/10 px-4 py-3 backdrop-blur-sm">
                        <p className="text-sm font-medium">{item}</p>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            </section>

            <section className="grid gap-4 md:grid-cols-3">
              {metrics.map((metric) => (
                <div key={metric.label} className="rounded-[1.25rem] border border-slate-200 bg-white/90 p-5 shadow-sm">
                  <p className="text-3xl font-semibold text-[#006A4E]">{metric.value}</p>
                  <p className="mt-2 text-sm font-medium text-slate-600">{metric.label}</p>
                </div>
              ))}
            </section>

            <section className="grid gap-4 xl:grid-cols-[1.15fr_0.85fr]">
              <div className="rounded-[1.5rem] border border-slate-200 bg-white/90 p-6 shadow-sm">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm font-semibold uppercase tracking-[0.28em] text-[#006A4E]">Dashboard</p>
                    <h2 className="mt-1 text-xl font-semibold text-slate-950">Live review queue</h2>
                  </div>
                  <div className="rounded-full bg-emerald-50 px-3 py-1 text-sm font-medium text-[#006A4E]">
                    7 new claims
                  </div>
                </div>
                <div className="mt-6 space-y-3">
                  {activities.map((activity) => (
                    <div key={activity.title} className="flex items-center justify-between rounded-2xl border border-slate-200 bg-slate-50/80 px-4 py-3">
                      <div>
                        <p className="text-sm font-semibold text-slate-900">{activity.title}</p>
                        <p className="text-xs text-slate-500">Updated 2 min ago</p>
                      </div>
                      <span className={`text-sm font-semibold ${activity.tone}`}>{activity.value}</span>
                    </div>
                  ))}
                </div>
              </div>

              <div className="rounded-[1.5rem] border border-slate-200 bg-white/90 p-6 shadow-sm">
                <p className="text-sm font-semibold uppercase tracking-[0.28em] text-[#006A4E]">Operational Status</p>
                <div className="mt-6 space-y-4">
                  <div className="rounded-2xl border border-emerald-100 bg-emerald-50/80 p-4">
                    <div className="flex items-center justify-between">
                      <p className="text-sm font-semibold text-slate-900">Health Check</p>
                      <span className="text-sm font-semibold text-[#006A4E]">{healthStatus.loading ? "Checking…" : "Live"}</span>
                    </div>
                    <p className="mt-2 text-sm text-slate-600">
                      {healthStatus.error
                        ? `Backend error: ${healthStatus.error}`
                        : `Backend responded: ${JSON.stringify(healthStatus.data)}`}
                    </p>
                  </div>
                  <div className="rounded-2xl border border-rose-100 bg-rose-50/80 p-4">
                    <div className="flex items-center justify-between">
                      <p className="text-sm font-semibold text-slate-900">Mock API Flow</p>
                      <span className="text-sm font-semibold text-[#F42A41]">{mockStatus.loading ? "Pending" : "Ready"}</span>
                    </div>
                    <p className="mt-2 text-sm text-slate-600">
                      {mockStatus.error
                        ? `Request failed: ${mockStatus.error}`
                        : mockStatus.data
                          ? `Last response: ${JSON.stringify(mockStatus.data).slice(0, 220)}`
                          : "Trigger the demo to confirm the frontend can talk to the backend."}
                    </p>
                  </div>
                </div>
              </div>
            </section>
          </main>
        </div>
      </div>
    </div>
  );
}
