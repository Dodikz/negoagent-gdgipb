const MOCK_SUPPLIERS = [
  { id: "kopikilat", name: "KopiKilat", price: "Rp92.000/kg", eta: "1 hari", mode: "AI" },
  { id: "tanigrosir", name: "TaniGrosir", price: "Rp95.000/kg", eta: "3 hari", mode: "AI" },
  { id: "mitraroast", name: "MitraRoast", price: "Rp89.000/kg", eta: "2 hari", mode: "AI" },
];

export default function App() {
  return (
    <div className="min-h-screen p-6 max-w-6xl mx-auto">
      <header className="mb-8 flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">NegoAgent.ai</h1>
          <p className="text-slate-400 text-sm">
            Agentic B2B Negotiation for UMKM — Powered by A2A &amp; Human-in-the-Loop
          </p>
        </div>
        <span className="text-xs px-3 py-1 rounded-full bg-emerald-500/15 text-emerald-300 border border-emerald-500/30">
          MVP Scaffold
        </span>
      </header>

      <section className="mb-6 rounded-xl border border-slate-800 bg-slate-900 p-4">
        <label className="block text-sm text-slate-300 mb-2">
          Perintah Pengadaan (Bahasa Alami)
        </label>
        <div className="flex gap-3">
          <input
            type="text"
            defaultValue="Butuh 50 kg biji kopi robusta, budget maksimal Rp4.500.000, kirim sebelum Jumat"
            className="flex-1 rounded-lg bg-slate-950 border border-slate-700 px-3 py-2 text-sm focus:outline-none focus:border-emerald-500"
          />
          <button className="rounded-lg bg-emerald-500 hover:bg-emerald-400 text-slate-950 font-semibold px-4 py-2 text-sm">
            Mulai Negosiasi
          </button>
        </div>
      </section>

      <section className="grid grid-cols-1 md:grid-cols-3 gap-4">
        {MOCK_SUPPLIERS.map((s) => (
          <div
            key={s.id}
            className="rounded-xl border border-slate-800 bg-slate-900 p-4 flex flex-col gap-2"
          >
            <div className="flex items-center justify-between">
              <h2 className="font-semibold">{s.name}</h2>
              <span className="text-xs px-2 py-0.5 rounded bg-sky-500/20 text-sky-300">
                {s.mode}
              </span>
            </div>
            <p className="text-sm text-slate-400">Estimasi tiba: {s.eta}</p>
            <p className="text-lg font-bold text-emerald-300">{s.price}</p>
            <div className="mt-2 text-xs text-slate-500 border-t border-slate-800 pt-2">
              Menunggu koneksi SSE ke backend FastAPI...
            </div>
          </div>
        ))}
      </section>
    </div>
  );
}
