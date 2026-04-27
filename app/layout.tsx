import type { Metadata, Viewport } from "next";
import { Geist } from "next/font/google";
import "./globals.css";
import { AppProviders } from "@/components/AppProviders";

const geist = Geist({ variable: "--font-geist-sans", subsets: ["latin"] });

export const metadata: Metadata = {
  title: "AiCoax — Your Mental Health Companion",
  description: "Evidence-based mental health support, psychoeducation, and behavioral change tools — powered by AI, guided by ethics.",
};

export const viewport: Viewport = {
  themeColor: "#0f172a",
  width: "device-width",
  initialScale: 1,
  maximumScale: 1,
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" data-theme="dark" className={`${geist.variable} h-full antialiased`}>
      <body className="min-h-full text-white" style={{ background: "transparent" }}>
        <AppProviders>{children}</AppProviders>
      </body>
    </html>
  );
}
