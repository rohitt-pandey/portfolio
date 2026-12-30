import { useState } from 'react';
import { PROFILE } from '../data/portfolioData';

export default function Navbar() {
  const [menuOpen, setMenuOpen] = useState(false);

  const closeMenu = () => setMenuOpen(false);

  return (
    <header className="navbar">
      <div className="container nav-inner">
        <a href="#home" className="brand-logo">
          {PROFILE.brand}
        </a>

        <nav className="nav-links" aria-label="Primary Navigation">
          <a href="#home" className="nav-link">Home</a>
          <a href="#services" className="nav-link">Services</a>
          <a href="#gallery" className="nav-link">Gallery</a>
          <a href="#contact" className="nav-link">Contact</a>
        </nav>

        <button
          type="button"
          className={`menu-toggle ${menuOpen ? 'open' : ''}`}
          onClick={() => setMenuOpen((prev) => !prev)}
          aria-label="Toggle navigation menu"
          aria-expanded={menuOpen}
        >
          <span />
          <span />
        </button>
      </div>

      {menuOpen && (
        <div className="mobile-menu open">
          <a href="#home" className="mobile-link" onClick={closeMenu}>Home</a>
          <a href="#services" className="mobile-link" onClick={closeMenu}>Services</a>
          <a href="#gallery" className="mobile-link" onClick={closeMenu}>Gallery</a>
          <a href="#contact" className="mobile-link" onClick={closeMenu}>Contact</a>
        </div>
      )}
    </header>
  );
}
