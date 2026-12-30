import { useState } from 'react';
import { FAQS } from '../data/portfolioData';

export default function FAQ() {
  const [openIndex, setOpenIndex] = useState(null);

  const toggleItem = (idx) => {
    setOpenIndex((prev) => (prev === idx ? null : idx));
  };

  return (
    <section className="faq-section" id="faq">
      <div className="container faq-grid">
        <div className="faq-intro">
          <h2 className="faq-heading">
            Frequently Asked
            <br />
            <span className="accent">Questions</span>
          </h2>
          <p className="faq-subtext">
            I will be happy to provide any information you need before starting
            work on your project. Just ask.
          </p>
          <a href="#contact" className="btn btn-primary">
            Ask Any Question
          </a>
        </div>

        <div className="faq-list">
          {FAQS.map((item, idx) => {
            const isOpen = openIndex === idx;
            return (
              <div className={`faq-item ${isOpen ? 'active' : ''}`} key={item.question}>
                <button
                  type="button"
                  className="faq-question"
                  aria-expanded={isOpen}
                  onClick={() => toggleItem(idx)}
                >
                  <span>{item.question}</span>
                  <span className="faq-icon" aria-hidden="true" />
                </button>
                <div
                  className="faq-answer"
                  style={{ maxHeight: isOpen ? '300px' : '0px' }}
                >
                  <p>{item.answer}</p>
                </div>
              </div>
            );
          })}
        </div>
      </div>
    </section>
  );
}
