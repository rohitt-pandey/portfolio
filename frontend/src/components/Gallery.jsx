import { GALLERY_ITEMS } from '../data/portfolioData';

export default function Gallery() {
  return (
    <section className="gallery-section" id="gallery">
      <div className="container">
        <div className="gallery-header">
          <h2 className="section-heading gallery-heading">
            Featured <span className="accent">Projects &amp; Gallery</span>
          </h2>
          <p className="gallery-subtitle">
            Production-grade Agentic AI workflows, distributed AWS systems, and
            open-source engineering highlights.
          </p>
        </div>

        <div className="gallery-grid">
          {GALLERY_ITEMS.map((item) => (
            <article className="gallery-card" key={item.id}>
              <div className="gallery-media">
                {item.image ? (
                  <img src={item.image} alt={item.title} />
                ) : (
                  <div className="gallery-visual">
                    <span className="gallery-badge">{item.category}</span>
                    <div className="gallery-metric">{item.highlight}</div>
                    <div className="gallery-flow">{item.architecture}</div>
                  </div>
                )}
              </div>

              <div className="gallery-body">
                <div className="gallery-top-row">
                  <h3 className="gallery-title">{item.title}</h3>
                  <span className="gallery-year">{item.year}</span>
                </div>

                <p className="gallery-desc">{item.description}</p>

                <div className="gallery-tags">
                  {item.tags.map((tag) => (
                    <span className="gallery-tag" key={tag}>
                      {tag}
                    </span>
                  ))}
                </div>

                {item.link && (
                  <a
                    href={item.link}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="gallery-link"
                  >
                    <span>View on GitHub</span>
                    <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
                      <line x1="7" y1="17" x2="17" y2="7" />
                      <polyline points="7 7 17 7 17 17" />
                    </svg>
                  </a>
                )}
              </div>
            </article>
          ))}
        </div>
      </div>
    </section>
  );
}
