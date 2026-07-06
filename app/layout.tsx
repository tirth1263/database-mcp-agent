import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  metadataBase: new URL("https://tirth1263.github.io/database-mcp-agent/"),
  title: "Database MCP Agent",
  description:
    "A conversational GibsonAI database assistant powered by Agno, Nebius, and the GibsonAI MCP server.",
  openGraph: {
    title: "Database MCP Agent",
    description:
      "Create projects, manage schemas, deploy changes, and query GibsonAI databases with natural language.",
    images: ["https://tirth1263.github.io/database-mcp-agent/images/database-assistant-hero.png"]
  }
};

export default function RootLayout({
  children
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
