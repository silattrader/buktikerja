import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "BuktiKerja — Evidence-Backed Skills Passport for Malaysian Graduates",
  description:
    "Show, don't claim: verify GitHub code and project reports against Malaysian job descriptions with deterministic citation checks.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body className="min-h-screen antialiased bg-slate-50 text-slate-900">
        {children}
      </body>
    </html>
  );
}
