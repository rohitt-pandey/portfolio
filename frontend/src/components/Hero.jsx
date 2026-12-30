import { MARQUEE_COL_1, MARQUEE_COL_2, PROFILE } from '../data/portfolioData';

export default function Hero() {
  return (
    <section className="hero-section" id="home">
      <div className="container hero-grid">
        {/* Left Column */}
        <div className="hero-content">
          <div className="availability-badge">
            <span className="availability-dot" aria-hidden="true" />
            <span>{PROFILE.availability}</span>
          </div>

          <h1 className="hero-title">
            {PROFILE.headline}
            <br />
            {PROFILE.headlineLine2}
          </h1>

          <p className="hero-subtitle">{PROFILE.subtitle}</p>

          <div className="hero-cta-group">
            <a href="#contact" className="btn btn-primary">
              <span>Get in Touch</span>
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                <line x1="5" y1="12" x2="19" y2="12" />
                <polyline points="12 5 19 12 12 19" />
              </svg>
            </a>

            <a
              href={PROFILE.githubUrl}
              target="_blank"
              rel="noopener noreferrer"
              className="btn btn-primary"
            >
              View GitHub
            </a>
          </div>

          <div className="hero-meta-row">
            <div className="meta-block">
              <span className="meta-label">Core Stack</span>
              <div className="tile-row">
                {/* Python */}
                <div className="neu-tile" title="Python" aria-label="Python">
                  <svg width="22" height="22" viewBox="0 0 24 24" fill="none" aria-hidden="true">
                    <path d="M11.9 2C7.8 2 8.1 3.8 8.1 3.8v1.9h3.9v.6H6.5S4 6 4 9.7s2.2 3.6 2.2 3.6h1.3v-1.7s-.1-2.2 2.1-2.2h3.7s2.1 0 2.1-2V4.1S15.7 2 11.9 2zm-2 1.2a.7.7 0 1 1 0 1.4.7.7 0 0 1 0-1.4z" fill="#3776AB" />
                    <path d="M12.1 22c4.1 0 3.8-1.8 3.8-1.8v-1.9H12v-.6h5.5s2.5.3 2.5-3.4-2.2-3.6-2.2-3.6h-1.3v1.7s.1 2.2-2.1 2.2h-3.7s-2.1 0-2.1 2v3.3S8.3 22 12.1 22zm2-1.2a.7.7 0 1 1 0-1.4.7.7 0 0 1 0 1.4z" fill="#FFD43B" />
                  </svg>
                </div>

                {/* FastAPI */}
                <div className="neu-tile" title="FastAPI" aria-label="FastAPI">
                  <svg width="22" height="22" viewBox="0 0 24 24" fill="none" aria-hidden="true">
                    <circle cx="12" cy="12" r="10" fill="#009688" />
                    <path d="M13.2 5.5L7.5 13h4.3l-1 5.5 5.7-7.5h-4.3l1-5.5z" fill="#ffffff" />
                  </svg>
                </div>

                {/* AI Orchestration */}
                <div className="neu-tile" title="AI Orchestration & Agents" aria-label="Agentic AI">
                  <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#ff004f" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                    <rect x="4" y="4" width="16" height="16" rx="4" />
                    <circle cx="9.5" cy="10.5" r="1.2" fill="#ff004f" />
                    <circle cx="14.5" cy="10.5" r="1.2" fill="#ff004f" />
                    <path d="M9 15h6" />
                  </svg>
                </div>

                {/* Docker */}
                <div className="neu-tile" title="Docker & Kubernetes" aria-label="Docker">
                  <svg width="22" height="22" viewBox="0 0 24 24" fill="#2496ED" aria-hidden="true">
                    <path d="M13 5h2.5v2.5H13V5zm-3.5 0H12v2.5H9.5V5zm3.5 3.2h2.5v2.5H13V8.2zm-3.5 0H12v2.5H9.5V8.2zm-3.5 0h2.5v2.5H6V8.2zm14.5 2.4c-.6-.4-1.6-.5-2.3-.3-.2-.8-.7-1.4-1.4-1.9l-.3-.2-.2.3c-.4.6-.5 1.6-.2 2.3.2.4.5.7.9.9H3.2l-.1.4c-.2 1.4.2 2.9 1.1 4 1 1.2 2.5 1.8 4.4 1.8 3.9 0 6.9-1.8 8.4-5.1.7 0 2.1.1 2.9-1.2.1-.1.2-.4.3-.6l-.7-.4z" />
                  </svg>
                </div>

                {/* AWS Cloud */}
                <div className="neu-tile" title="AWS Cloud" aria-label="AWS Cloud">
                  <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#38bdf8" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                    <path d="M17.5 19H9a5 5 0 1 1 .9-9.9 6 6 0 0 1 11.4 2.1A4 4 0 0 1 17.5 19z" />
                  </svg>
                </div>

                {/* PostgreSQL & Redis */}
                <div className="neu-tile" title="PostgreSQL & Redis" aria-label="Databases">
                  <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#a78bfa" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                    <ellipse cx="12" cy="5" rx="8" ry="3" />
                    <path d="M4 5v14c0 1.66 3.58 3 8 3s8-1.34 8-3V5" />
                    <path d="M4 12c0 1.66 3.58 3 8 3s8-1.34 8-3" />
                  </svg>
                </div>
              </div>
            </div>

            <div className="meta-block">
              <span className="meta-label">Connect With Me</span>
              <div className="tile-row">
                <a
                  href={PROFILE.linkedinUrl}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="neu-tile neu-tile-link"
                  title="LinkedIn"
                  aria-label="Connect on LinkedIn"
                >
                  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                    <path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z" />
                    <rect x="2" y="9" width="4" height="12" />
                    <circle cx="4" cy="4" r="2" />
                  </svg>
                </a>

                <a
                  href={PROFILE.githubUrl}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="neu-tile neu-tile-link"
                  title="GitHub"
                  aria-label="View GitHub Profile"
                >
                  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                    <path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0 0-.94-2.61c3.14-.35 6.44-1.54 6.44-7A5.44 5.44 0 0 0 20 4.77 5.07 5.07 0 0 0 19.91 1S18.73.65 16 2.48a13.38 13.38 0 0 0-7 0C6.27.65 5.09 1 5.09 1A5.07 5.07 0 0 0 5 4.77a5.44 5.44 0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7A3.37 3.37 0 0 0 9 18.13V22" />
                  </svg>
                </a>
              </div>
            </div>
          </div>
        </div>

        {/* Right Column: Dual-Column Vertical Marquee */}
        <div className="hero-marquee-wrap" aria-hidden="true">
          <div className="marquee-col">
            <div className="marquee-track marquee-up">
              {[...MARQUEE_COL_1, ...MARQUEE_COL_1].map((label, idx) => (
                <div className="marquee-card" key={`col1-${idx}`}>
                  {label}
                </div>
              ))}
            </div>
          </div>

          <div className="marquee-col">
            <div className="marquee-track marquee-down">
              {[...MARQUEE_COL_2, ...MARQUEE_COL_2].map((label, idx) => (
                <div className="marquee-card" key={`col2-${idx}`}>
                  {label}
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
