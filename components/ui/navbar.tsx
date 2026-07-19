import Link from "next/link";

const navItems = [
  { label: "Overview", href: "#overview" },
  { label: "Evidence", href: "#evidence" },
  { label: "Verification", href: "#verify" },
  { label: "Audit", href: "#audit" },
];

export function Navbar() {
  return (
    <header
      className="border-b border-emerald-100/80 bg-white/90 backdrop-blur"
      style={{ fontFamily: '"Noto Sans Bengali", "Inter", sans-serif' }}
    >
      <div className="mx-auto flex max-w-7xl flex-wrap items-center justify-between gap-4 px-4 py-4 sm:px-6 lg:px-8">
        <Link href="/" className="flex items-center gap-3">
          <div className="flex h-10 w-10 items-center justify-center rounded-full border border-[#006A4E]/20 bg-[#006A4E]/10 shadow-sm">
            <span className="text-[0.65rem] font-semibold uppercase tracking-[0.32em] text-[#006A4E]">
              SR
            </span>
          </div>
          <div className="min-w-0">
            <p className="text-sm font-semibold uppercase tracking-[0.24em] text-[#006A4E]">
              Secure RAG Firewall
            </p>
            <p className="text-xs text-slate-600">Bangladesh Fact-Checking</p>
          </div>
        </Link>

        <nav className="hidden items-center gap-1 rounded-full border border-slate-200 bg-slate-50/80 p-1.5 md:flex">
          {navItems.map((item) => (
            <Link
              key={item.label}
              href={item.href}
              className="rounded-full px-3 py-2 text-sm font-medium text-slate-700 transition hover:bg-white hover:text-[#006A4E]"
            >
              {item.label}
            </Link>
          ))}
        </nav>

        <div className="flex items-center gap-2">
          <a
            href="#evidence"
            className="hidden rounded-full border border-slate-200 px-4 py-2 text-sm font-medium text-slate-700 transition hover:border-[#006A4E]/30 hover:text-[#006A4E] sm:inline-flex"
          >
            Evidence Review
          </a>
          <a
            href="#verify"
            className="inline-flex items-center rounded-full bg-[#006A4E] px-4 py-2 text-sm font-semibold text-white shadow-[0_10px_30px_rgba(0,106,78,0.2)] transition hover:bg-[#00523e]"
          >
            Launch Console
          </a>
        </div>
      </div>
    </header>
  );
}
