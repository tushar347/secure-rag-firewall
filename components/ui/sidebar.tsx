const navigation = [
  { label: "Overview", icon: "◉", active: true },
  { label: "Evidence", icon: "◌" },
  { label: "Verification", icon: "◌" },
  { label: "Audit", icon: "◌" },
  { label: "Settings", icon: "◌" },
];

export function Sidebar() {
  return (
    <aside className="hidden h-screen w-72 flex-col border-r border-emerald-100/80 bg-white/90 px-5 py-6 shadow-[0_16px_60px_rgba(0,0,0,0.04)] backdrop-blur lg:flex">
      <div className="mb-8 flex items-center gap-3">
        <div className="flex h-11 w-11 items-center justify-center rounded-2xl bg-[#006A4E] text-sm font-semibold uppercase tracking-[0.3em] text-white">
          SR
        </div>
        <div>
          <p className="text-sm font-semibold uppercase tracking-[0.24em] text-[#006A4E]">
            Secure RAG
          </p>
          <p className="text-xs text-slate-600">Firewall Console</p>
        </div>
      </div>

      <nav className="space-y-2">
        {navigation.map((item) => (
          <button
            key={item.label}
            type="button"
            className={`flex w-full items-center gap-3 rounded-2xl px-3 py-3 text-left text-sm font-medium transition ${
              item.active
                ? "bg-[#006A4E] text-white shadow-[0_12px_30px_rgba(0,106,78,0.2)]"
                : "text-slate-700 hover:bg-emerald-50 hover:text-[#006A4E]"
            }`}
          >
            <span className="text-base">{item.icon}</span>
            <span>{item.label}</span>
          </button>
        ))}
      </nav>

      <div className="mt-auto rounded-3xl border border-emerald-100 bg-gradient-to-br from-[#006A4E] to-[#0a8b62] p-4 text-white">
        <p className="text-xs font-semibold uppercase tracking-[0.28em] text-emerald-100">
          Security Layer
        </p>
        <p className="mt-2 text-sm font-medium">
          Prompt-injection defense and evidence provenance are active.
        </p>
      </div>
    </aside>
  );
}
