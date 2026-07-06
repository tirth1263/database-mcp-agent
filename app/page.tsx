import Image from "next/image";
import {
  ArrowRight,
  Boxes,
  BrainCircuit,
  CheckCircle2,
  Database,
  GitBranch,
  Rocket,
  ShieldCheck,
  Sparkles,
  Terminal
} from "lucide-react";

const capabilities = [
  {
    icon: Boxes,
    title: "Project creation",
    text: "Spin up GibsonAI database projects from natural-language product requirements."
  },
  {
    icon: Database,
    title: "Schema design",
    text: "Define tables, relationships, constraints, indexes, and practical naming patterns."
  },
  {
    icon: Rocket,
    title: "Deployment flow",
    text: "Use the GibsonAI MCP server to apply database changes with clearer review moments."
  },
  {
    icon: ShieldCheck,
    title: "Best practices",
    text: "Get grounded guidance for safer migrations, structure, and maintainable data models."
  }
];

const stack = ["Agno agent", "Nebius Llama 3.1 70B", "MCPTools", "gibson-cli", "GibsonAI"];
const siteBasePath = process.env.NEXT_PUBLIC_SITE_BASE_PATH ?? "";
const heroImageSrc = `${siteBasePath}/images/database-assistant-hero.png`;

export default function Home() {
  return (
    <main>
      <section id="top" className="hero" aria-label="Database MCP Agent overview">
        <Image
          src={heroImageSrc}
          alt="AI database assistant interface with schema tables and deployment controls"
          fill
          priority
          sizes="100vw"
          className="heroImage"
        />
        <div className="heroOverlay" />
        <nav className="topbar" aria-label="Primary">
          <a className="brand" href="#top" aria-label="Database MCP Agent home">
            <Database size={20} aria-hidden />
            <span>Database MCP Agent</span>
          </a>
          <a className="navLink" href="https://github.com/tirth1263/database-mcp-agent">
            <GitBranch size={18} aria-hidden />
            <span>GitHub</span>
          </a>
        </nav>
        <div className="heroContent">
          <p className="eyebrow">
            <Sparkles size={16} aria-hidden />
            Agno + GibsonAI MCP + Nebius
          </p>
          <h1>Database MCP Agent</h1>
          <p className="heroCopy">
            A conversational GibsonAI database assistant that creates projects, designs schemas,
            deploys changes, and answers database questions from a focused Python CLI.
          </p>
          <div className="heroActions">
            <a className="primaryButton" href="https://github.com/tirth1263/database-mcp-agent">
              <GitBranch size={18} aria-hidden />
              <span>View repository</span>
            </a>
            <a className="secondaryButton" href="#quickstart">
              <Terminal size={18} aria-hidden />
              <span>Quickstart</span>
            </a>
          </div>
        </div>
      </section>

      <section id="quickstart" className="quickstart">
        <div className="sectionHeader">
          <p className="eyebrow compact">
            <Terminal size={15} aria-hidden />
            Setup
          </p>
          <h2>Clone, configure, and run the assistant.</h2>
        </div>
        <div className="commandPanel" aria-label="Installation commands">
          <code>git clone https://github.com/tirth1263/database-mcp-agent.git</code>
          <code>cd database-mcp-agent</code>
          <code>uv venv && uv pip install -e .</code>
          <code>python main.py &quot;Create an e-commerce database schema.&quot;</code>
        </div>
      </section>

      <section className="capabilities" aria-label="Agent capabilities">
        <div className="sectionHeader">
          <p className="eyebrow compact">
            <BrainCircuit size={15} aria-hidden />
            Capabilities
          </p>
          <h2>Built for practical AI database work.</h2>
        </div>
        <div className="capabilityGrid">
          {capabilities.map((item) => {
            const Icon = item.icon;
            return (
              <article className="capabilityCard" key={item.title}>
                <Icon size={24} aria-hidden />
                <h3>{item.title}</h3>
                <p>{item.text}</p>
              </article>
            );
          })}
        </div>
      </section>

      <section className="architecture" aria-label="Architecture">
        <div className="sectionHeader">
          <p className="eyebrow compact">
            <CheckCircle2 size={15} aria-hidden />
            Architecture
          </p>
          <h2>Natural language meets real GibsonAI tooling.</h2>
        </div>
        <div className="stackFlow">
          {stack.map((item, index) => (
            <div className="stackItem" key={item}>
              <span>{item}</span>
              {index < stack.length - 1 ? <ArrowRight size={18} aria-hidden /> : null}
            </div>
          ))}
        </div>
      </section>
    </main>
  );
}
