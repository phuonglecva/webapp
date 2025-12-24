"use client";

import { use, useEffect, useMemo, useState } from "react";

type Stats = Record<string, number>;

type VideoItem = {
  desc?: string;
  author?: string;
  video_url?: string;
  cover_url?: string;
  cover_base64?: string;
  statistics?: Stats;
  [key: string]: any;
};

export default function Home() {
  const API_BASE = process.env.NEXT_PUBLIC_API_BASE;

  const [query, setQuery] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [items, setItems] = useState<VideoItem[]>([]);
  const [total, setTotal] = useState(10);
  const [offset, setOffset] = useState(0);
  const PAGE_SIZE = 5;
  const [page_size, setPageSize] = useState(PAGE_SIZE);

  const [page, setPage] = useState(1);
  const [totalPages, setTotalPages] = useState(1);
  const [pageItems, setPageItems] = useState<VideoItem[]>([]);
  
  const pagerBtn: React.CSSProperties = {
    padding: "6px 12px",
    cursor: page === 1 || page === totalPages ? "not-allowed" : "pointer",
    background: page === 1 || page === totalPages ? "#e5e7eb" : "#3b82f6", // gray-300 or blue-500
    color: page === 1 || page === totalPages ? "#9ca3af" : "#ffffff", // gray-400 or white
    border: "none",
    borderRadius: "6px",
    fontSize: "13px",
    fontWeight: 500,
  };
  const leftPaperBtn: React.CSSProperties = {
    padding: "6px 12px",
    cursor: page === 1 ? "not-allowed" : "pointer",
    background: page === 1 ? "#e5e7eb" : "#3b82f6", // gray-300 or blue-500
    color: page === 1 ? "#9ca3af" : "#ffffff", // gray-400 or white
    border: "none",
    borderRadius: "6px",
    fontSize: "13px",
    fontWeight: 500,
  };
  const rightPagerBtn: React.CSSProperties = {
    padding: "6px 12px",
    cursor: page === totalPages ? "not-allowed" : "pointer",
    background: page === totalPages ? "#e5e7eb" : "#3b82f6", // gray-300 or blue-500
    color: page === totalPages ? "#9ca3af" : "#ffffff", // gray-400 or white
    border: "none",
    borderRadius: "6px",
    fontSize: "13px",
    fontWeight: 500,
  };  
  useEffect(() => {
    const saved = localStorage.getItem("douyin_ui_state");
    if (!saved) return;

    try {
      const s = JSON.parse(saved);
      if (typeof s.query === "string") setQuery(s.query);
      if (typeof s.page === "number") setPage(s.page);
      if (typeof s.page_size === "number") setPageSize(s.page_size);
      if (Array.isArray(s.items)) setItems(s.items);
    } catch {}
  }, []);

  useEffect(() => {
    localStorage.setItem("douyin_ui_state", JSON.stringify({ 
      query, page, page_size, items
     }));
  }, [query, page, page_size, items]);
  useMemo(() => {
    // call API when total changes
    if (query.trim()) {
      onSearch();
    }
  }
  , [total]);
  // Collect all stats keys across items to build table columns
  const statKeys = useMemo(() => {
    const s = new Set<string>();
    for (const it of items) {
      const st = it.statistics || {};
      for (const k of Object.keys(st)) s.add(k);
    }
    return Array.from(s);
  }, [items]);
  // page change effect
  useMemo(() => {
    setPageItems(items.slice((page - 1) * PAGE_SIZE, page * PAGE_SIZE));
  }, [page, items]);

  useMemo(() => {
    setPage(1);
    setTotalPages(Math.ceil(items.length / page_size));
    setPageItems(items.slice(0, page_size));
  }, [page_size]);
  async function onSearch() {
    setLoading(true);
    setError("");
    setItems([]);

    try {
      // Change endpoint + method to match your backend
      // Example: GET /api/douyin/search?q=...
      const res = await fetch(`${API_BASE}/search_douyin_v2?q=${encodeURIComponent(query)}&limit=${total}&offset=${offset}`, {
        method: "GET",
      });

      if (!res.ok) {
        const txt = await res.text();
        // log response
        console.error("Error response:", txt);
        throw new Error(`HTTP ${res.status}: ${txt}`);
      }

      const json = await res.json();

      // If backend returns a list directly:
      const list = Array.isArray(json) ? json : (json.items ?? json.data ?? []);
      if (!Array.isArray(list)) throw new Error("Response is not a list. Expected [] or {items: []}.");

      setItems(list as VideoItem[]);
      setTotalPages(Math.ceil(list.length / page_size));
      setPageItems((list as VideoItem[]).slice((page - 1) * page_size, page * page_size));
    } catch (e: any) {
      setError(e?.message ?? "Unknown error");
    } finally {
      setLoading(false);
    }
  }

  function openVideo(url?: string) {
    if (!url) return;
    window.open(url, "_blank", "noopener,noreferrer");
  }

  async function copyText(text?: string) {
    if (!text) return;
    await navigator.clipboard.writeText(text);
    alert("Copied!");
  }

  return (
    <main style={{ maxWidth: 1200, margin: "32px auto", padding: "0 16px", fontFamily: "system-ui" }}>
      <h1 style={{ fontSize: 26, fontWeight: 700 }}>Douyin Search</h1>
      {/* dropdown to choose limit */}
      <select value={total} onChange={(e) => setTotal(Number(e.target.value))} style={{ marginBottom: 16, padding: 8, fontSize: 16,  backgroundColor: "gray" }}>
        {[5, 10, 15, 25, 50, 100].map((val) => (
          <option key={val} value={val}>
            Total: {val}
          </option>
        ))}
      </select>
      <select value={page_size} onChange={(e) => setPageSize(Number(e.target.value))} style={{ marginLeft: 16, marginBottom: 16, padding: 8, fontSize: 16, backgroundColor: "gray" }}>
        {[5, 10, 15, 25].map((val) => (
          <option key={val} value={val}>
            Page Size: {val}
          </option>
        ))}
      </select>

      <div style={{ display: "inline-flex", justifyContent: "center", gap: 12, marginTop: 16, marginLeft: 16 }}>
      <button
        style={leftPaperBtn}
        disabled={page === 1}
        onClick={() => setPage(p => p - 1)}
      >
        ←
      </button>

      <span>{page} / {totalPages}</span>

      <button
        style={rightPagerBtn}
        disabled={page === totalPages}
        onClick={() => setPage(p => p + 1)}
      >
        →
      </button>
    </div>


      <div style={{ display: "flex", gap: 10, marginTop: 14 }}>
        <input
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Search keyword / author / tag..."
          style={{ flex: 1, padding: 12, fontSize: 16, border: "1px solid #ccc", borderRadius: 6 }}
          onKeyDown={(e) => {
            if (e.key === "Enter") onSearch();
          }}
        />
        <button
          onClick={onSearch}
          disabled={loading || !query.trim()}
          style={{ padding: "12px 16px", fontSize: 16, cursor: "pointer" }}
        >
          {loading ? "Searching..." : "Search"}
        </button>
      </div>

      {error && (
        <div style={{ marginTop: 12, color: "crimson" }}>
          <b>Error:</b> {error}
        </div>
      )}

      {pageItems.length > 0 && (
        <div style={{ marginTop: 16, overflow: "auto", border: "1px solid #e5e5e5", borderRadius: 12 }}>
          <table style={{ borderCollapse: "collapse", width: "100%", minWidth: 900 }}>
            <thead>
              <tr>
                <th style={th}>#</th>
                <th style={th}>Cover</th>
                <th style={th}>Video</th>
                <th style={th}>author</th>
                <th style={th}>desc</th>
                <th style={th}>video_url</th>
                {statKeys.map((k) => (
                  <th key={k} style={th}>{k}</th>
                ))}
                <th style={th}>actions</th>
              </tr>
            </thead>

            <tbody>
              {pageItems.map((it, idx) => (
                <tr key={idx} style={{ borderTop: "1px solid #eee" }}>
                  <td style={td}>{idx + 1}</td>
                  {/* COVER COLUMN */}
                  <td style={{ ...td, minWidth: 120 }}>
                    {it.cover_base64 ? (
                      <img src={`data:image/jpeg;base64,${it.cover_base64}`} alt="cover" style={{ maxWidth: 120, maxHeight: 120, objectFit: "contain" }} />
                    ) : (
                      "-"
                    )}
                  </td>
                  {/* VIDEO COLUMN */}
                  <td style={{ ...td, minWidth: 220 }}>
                    {it.video_url ? (
                      <video
                        src={`${API_BASE}/api/video/proxy?url=${encodeURIComponent(it.video_url)}`}
                        controls
                        preload="none"
                        style={{ width: 200, maxHeight: 360 }}
                      />
                    ) : (
                      "-"
                    )}
                  </td>

                  <td style={td}>{it.author ?? ""}</td>

                  <td style={{ ...td, maxWidth: 420 }}>
                    <div style={{ whiteSpace: "pre-wrap" }}>
                      {it.desc ?? ""}
                    </div>
                  </td>

                  <td style={{ ...td, maxWidth: 360 }}>
                    {it.video_url ? (
                      <a href={it.video_url} target="_blank" rel="noreferrer">
                        open
                      </a>
                    ) : (
                      ""
                    )}
                  </td>

                  {statKeys.map((k) => (
                    <td key={k} style={td}>
                      {(it.statistics && typeof it.statistics[k] === "number") ? it.statistics[k] : ""}
                    </td>
                  ))}

                  <td style={td}>
                    <div style={{ display: "flex", gap: 8, flexWrap: "wrap" }}>
                      <button style={btn} onClick={() => openVideo(it.video_url)}>Play</button>
                      <button style={btn} onClick={() => copyText(it.video_url)}>Copy link</button>
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>

          </table>
        </div>
      )}

      {items.length === 0 && !loading && !error && (
        <p style={{ marginTop: 16, opacity: 0.7 }}>No results yet. Type a query and search.</p>
      )}
    </main>
  );
}


const th: React.CSSProperties = {
  textAlign: "left",
  padding: "12px 14px",
  position: "sticky",
  top: 0,

  // clearer header
  background: "#ffffff",
  color: "#061529ff", // slate-800
  borderBottom: "2px solid #0f3a8fff",

  fontWeight: 600,
  fontSize: "14px",
  whiteSpace: "nowrap",
};

const td: React.CSSProperties = {
  padding: "12px 14px",

  // better text readability
  color: "#f3f5faff", // slate-700
  fontSize: "14px",
  lineHeight: "1.5",

  verticalAlign: "middle",
  whiteSpace: "nowrap",
  borderBottom: "1px solid #f1f5f9",
};

const btn: React.CSSProperties = {
  padding: "6px 12px",
  cursor: "pointer",

  background: "#3b82f6", // blue-500
  color: "#14168cff",
  border: "none",
  borderRadius: "6px",

  fontSize: "13px",
  fontWeight: 500,
};
