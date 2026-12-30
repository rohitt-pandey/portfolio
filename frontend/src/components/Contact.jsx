import { useState } from 'react';
import { PROFILE } from '../data/portfolioData';

const INITIAL_FORM = {
  name: '',
  phone: '',
  email: '',
  budget: '',
  message: '',
};

export default function Contact() {
  const [form, setForm] = useState(INITIAL_FORM);
  const [status, setStatus] = useState({ type: '', text: '' });
  const [submitting, setSubmitting] = useState(false);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setForm((prev) => ({ ...prev, [name]: value }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setStatus({ type: '', text: '' });
    setSubmitting(true);

    try {
      const res = await fetch('/api/contact', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(form),
      });

      const data = await res.json();
      if (!res.ok) {
        throw new Error(data.detail || 'Unable to submit inquiry.');
      }

      setStatus({ type: 'success', text: data.message });
      setForm(INITIAL_FORM);
    } catch (err) {
      setStatus({
        type: 'error',
        text: err.message || 'Could not reach the backend server. Please try again.',
      });
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <section className="contact-section" id="contact">
      <div className="container contact-grid">
        <aside className="contact-card profile-card">
          <div className="profile-image-wrap">
            <img src="/profile.jpg" alt={PROFILE.name} className="profile-photo" />
          </div>

          <h2 className="profile-name">{PROFILE.name}</h2>
          <p className="profile-bio">{PROFILE.bio}</p>
          <p className="profile-email">
            Email: <a href={`mailto:${PROFILE.email}`}>{PROFILE.email}</a>
          </p>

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
          </div>
        </aside>

        <div className="contact-card form-card">
          <form className="contact-form" onSubmit={handleSubmit}>
            <div className="form-row-2">
              <div className="form-group">
                <label htmlFor="name">
                  Name<span className="req">*</span>
                </label>
                <input
                  id="name"
                  name="name"
                  type="text"
                  placeholder="Enter your name"
                  value={form.name}
                  onChange={handleChange}
                  required
                />
              </div>

              <div className="form-group">
                <label htmlFor="phone">
                  Phone Number<span className="req">*</span>
                </label>
                <input
                  id="phone"
                  name="phone"
                  type="tel"
                  placeholder="Enter your Phone Number"
                  value={form.phone}
                  onChange={handleChange}
                  required
                />
              </div>
            </div>

            <div className="form-group">
              <label htmlFor="email">
                Email<span className="req">*</span>
              </label>
              <input
                id="email"
                name="email"
                type="email"
                placeholder="Enter your email"
                value={form.email}
                onChange={handleChange}
                required
              />
            </div>

            <div className="form-group">
              <label htmlFor="budget">
                Inquiry Type<span className="req">*</span>
              </label>
              <select
                id="budget"
                name="budget"
                value={form.budget}
                onChange={handleChange}
                required
              >
                <option value="" disabled>
                  Select
                </option>
                <option value="Internship Opportunity">Internship Opportunity</option>
                <option value="Freelance Project">Freelance Project</option>
                <option value="Backend / AI Engineering Role">Backend / AI Engineering Role</option>
                <option value="Open Source / Collaboration">Open Source / Collaboration</option>
                <option value="Other">Other</option>
              </select>
            </div>

            <div className="form-group">
              <label htmlFor="message">
                Message<span className="req">*</span>
              </label>
              <textarea
                id="message"
                name="message"
                rows="5"
                placeholder="Describe your project..."
                value={form.message}
                onChange={handleChange}
                required
              />
            </div>

            <button type="submit" className="btn btn-primary btn-full" disabled={submitting}>
              {submitting ? 'Sending...' : 'Submit'}
            </button>

            {status.text && (
              <p className={`form-status ${status.type}`} role="status" aria-live="polite">
                {status.text}
              </p>
            )}
          </form>
        </div>
      </div>
    </section>
  );
}
