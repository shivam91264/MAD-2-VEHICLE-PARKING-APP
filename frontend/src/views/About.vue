<template>
  <div class="about-page-wrapper">
    <Navbar />

    <main class="about-page">
      <!-- HERO SECTION -->
      <section class="hero-section">
        <img
          src="../assets/car-3.jpg"
          class="hero-bg-image"
          alt="Parking lot banner"
        />
        <div class="hero-overlay"></div>

        <div class="container hero-content">
          <div class="row">
            <div class="col-lg-8 col-xl-7">
              <span class="hero-eyebrow">About Us</span>
              <h1 class="hero-title">
                Parking shouldn't take half your trip.
              </h1>
              <p class="hero-subtitle">
                We built a simple platform that helps drivers find open spots
                faster and gives lot managers a clear view of every space.
              </p>

              <div class="hero-tags">
                <span class="hero-tag">
                  <i class="bi bi-check-circle-fill"></i>
                  Live availability
                </span>
                <span class="hero-tag">
                  <i class="bi bi-check-circle-fill"></i>
                  Easy booking
                </span>
                <span class="hero-tag">
                  <i class="bi bi-check-circle-fill"></i>
                  Clear parking logs
                </span>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- HIGHLIGHTS STRIP (Static overview — no fake metrics) -->
      <section class="highlights-section">
        <div class="container">
          <div class="highlights-card">
            <div class="row g-4">
              <div class="col-6 col-lg-3">
                <div class="highlight-item">
                  <div class="highlight-icon">
                    <i class="bi bi-clock"></i>
                  </div>
                  <div>
                    <h2 class="highlight-title">Anytime access</h2>
                    <p class="highlight-text">
                      Check lots and open spaces whenever you plan a trip.
                    </p>
                  </div>
                </div>
              </div>

              <div class="col-6 col-lg-3">
                <div class="highlight-item">
                  <div class="highlight-icon">
                    <i class="bi bi-calendar-check"></i>
                  </div>
                  <div>
                    <h2 class="highlight-title">Quick booking</h2>
                    <p class="highlight-text">
                      Reserve a spot ahead so it is waiting when you arrive.
                    </p>
                  </div>
                </div>
              </div>

              <div class="col-6 col-lg-3">
                <div class="highlight-item">
                  <div class="highlight-icon">
                    <i class="bi bi-journal-text"></i>
                  </div>
                  <div>
                    <h2 class="highlight-title">Full history</h2>
                    <p class="highlight-text">
                      Keep past sessions and summaries organized in one place.
                    </p>
                  </div>
                </div>
              </div>

              <div class="col-6 col-lg-3">
                <div class="highlight-item">
                  <div class="highlight-icon">
                    <i class="bi bi-grid"></i>
                  </div>
                  <div>
                    <h2 class="highlight-title">Admin friendly</h2>
                    <p class="highlight-text">
                      Manage lots, spaces, and reservations from one dashboard.
                    </p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- WHO WE ARE -->
      <section class="page-section bg-white-surface">
        <div class="container">
          <div class="row align-items-center g-4 g-lg-5">
            <div class="col-lg-6">
              <div class="story-media-frame">
                <img
                  src="../assets/park-3.jpg"
                  class="story-image"
                  alt="Parking lot image showing our story"
                />
                <div class="media-caption">
                  <i class="bi bi-geo-alt"></i>
                  <span>Built for everyday city parking</span>
                </div>
              </div>
            </div>

            <div class="col-lg-6">
              <span class="section-eyebrow">Who We Are</span>
              <h2 class="section-title">
                A straightforward way to handle city parking
              </h2>
              <p class="section-copy">
                Finding a parking spot in a busy area usually takes more
                guesswork than it should. This platform started with a simple
                goal: show drivers clear availability before they head out, and
                give lot managers tools that actually save time.
              </p>
              <p class="section-copy mb-4">
                Instead of rough estimates or scattered notes, everything sits
                in one clean place—from open slots and active reservations to
                past parking records.
              </p>

              <ul class="pillar-list list-unstyled mb-0">
                <li class="pillar-item">
                  <div class="pillar-icon">
                    <i class="bi bi-shield-check"></i>
                  </div>
                  <div>
                    <strong class="pillar-title">Reliable</strong>
                    <p class="pillar-text">
                      Built to stay consistent, accurate, and ready whenever you
                      need a spot.
                    </p>
                  </div>
                </li>

                <li class="pillar-item">
                  <div class="pillar-icon">
                    <i class="bi bi-search-heart"></i>
                  </div>
                  <div>
                    <strong class="pillar-title">Practical</strong>
                    <p class="pillar-text">
                      Focused on features that cut down waiting and everyday
                      confusion.
                    </p>
                  </div>
                </li>

                <li class="pillar-item">
                  <div class="pillar-icon">
                    <i class="bi bi-check-circle-fill"></i>
                  </div>
                  <div>
                    <strong class="pillar-title">User first</strong>
                    <p class="pillar-text">
                      Clean layouts and simple steps for both first-time drivers
                      and daily visitors.
                    </p>
                  </div>
                </li>
              </ul>
            </div>
          </div>
        </div>
      </section>

      <!-- WHAT WE OFFER -->
      <section class="page-section bg-light-surface">
        <div class="container">
          <div class="section-header text-center">
            <span class="section-eyebrow">What We Offer</span>
            <h2 class="section-title">Simple tools for every parking trip</h2>
            <p class="section-subtitle mx-auto">
              Everything you need to find an open space, reserve it on time, and
              keep track of your visits.
            </p>
          </div>

          <div class="row g-4">
            <div class="col-md-4">
              <div class="feature-card h-100">
                <div class="feature-icon-box">
                  <i class="bi bi-search-heart"></i>
                </div>
                <h3 class="card-heading">Easy Spot Finding</h3>
                <p class="card-text">
                  Browse nearby parking lots and check which spaces are free
                  before you drive in.
                </p>
              </div>
            </div>

            <div class="col-md-4">
              <div class="feature-card h-100">
                <div class="feature-icon-box">
                  <i class="bi bi-calendar-check"></i>
                </div>
                <h3 class="card-heading">Simple Pre-Booking</h3>
                <p class="card-text">
                  Reserve an available spot ahead of time so you can arrive
                  without circling the block.
                </p>
              </div>
            </div>

            <div class="col-md-4">
              <div class="feature-card h-100">
                <div class="feature-icon-box">
                  <i class="bi bi-credit-card"></i>
                </div>
                <h3 class="card-heading">Clear Payments &amp; Records</h3>
                <p class="card-text">
                  Track booking times, parking costs, and past sessions cleanly
                  whenever you need them.
                </p>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- HOW IT WORKS (Static process overview) -->
      <section class="page-section bg-white-surface border-y-subtle">
        <div class="container">
          <div class="section-header text-center">
            <span class="section-eyebrow">How It Works</span>
            <h2 class="section-title">Three steps from search to parked</h2>
          </div>

          <div class="row g-4">
            <div class="col-md-4">
              <div class="step-card h-100">
                <span class="step-number">01</span>
                <h3 class="card-heading">Look up a lot</h3>
                <p class="card-text">
                  Search parking locations and review open spaces, details, and
                  rates at a glance.
                </p>
              </div>
            </div>

            <div class="col-md-4">
              <div class="step-card h-100">
                <span class="step-number">02</span>
                <h3 class="card-heading">Reserve a space</h3>
                <p class="card-text">
                  Pick an available spot and confirm your booking right from
                  your dashboard.
                </p>
              </div>
            </div>

            <div class="col-md-4">
              <div class="step-card h-100">
                <span class="step-number">03</span>
                <h3 class="card-heading">Park and track</h3>
                <p class="card-text">
                  Check your active session, view your summary, and look back at
                  your history anytime.
                </p>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- OUR GUIDING PRINCIPLES -->
      <section class="page-section bg-light-surface">
        <div class="container">
          <div class="section-header text-center">
            <span class="section-eyebrow">Our Guiding Principles</span>
            <h2 class="section-title">What guides how we build</h2>
            <p class="section-subtitle mx-auto">
              Two simple ideas behind every screen on this platform.
            </p>
          </div>

          <div class="row g-4 justify-content-center">
            <div class="col-lg-5 col-md-6">
              <div class="principle-card mission-accent h-100">
                <div class="principle-icon mission-icon">
                  <i class="bi bi-bullseye"></i>
                </div>
                <h3 class="principle-heading">Our Mission</h3>
                <p class="card-text">
                  To make everyday parking calm and predictable. We build tools
                  that save drivers time and help cities make better use of the
                  parking spaces they already have.
                </p>
              </div>
            </div>

            <div class="col-lg-5 col-md-6">
              <div class="principle-card vision-accent h-100">
                <div class="principle-icon vision-icon">
                  <i class="bi bi-binoculars-fill"></i>
                </div>
                <h3 class="principle-heading">Our Vision</h3>
                <p class="card-text">
                  A future where finding a parking spot is never the stressful
                  part of a trip—just a quick step handled clearly before you
                  leave.
                </p>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- CLOSING BAND -->
      <section class="closing-section bg-light-surface">
        <div class="container">
          <div class="closing-banner">
            <div class="row align-items-center g-3">
              <div class="col-lg-8">
                <h2 class="closing-title">
                  Designed for daily drivers. Ready for growing lots.
                </h2>
                <p class="closing-text mb-0">
                  Whether you are booking one spot for the afternoon or keeping
                  track of multiple locations, everything stays organized in one
                  place.
                </p>
              </div>
              <div class="col-lg-4 text-lg-end">
                <span class="role-badge">
                  <i class="bi bi-check-circle-fill"></i>
                  Drivers &amp; Administrators
                </span>
              </div>
            </div>
          </div>
        </div>
      </section>
    </main>

    <Footer />
  </div>
</template>

<script>
import Footer from '../components/Footer.vue';
import Navbar from '../components/Navbar.vue';

export default {
  name: 'AboutUsPage',
  components: {
    Navbar,
    Footer
  }
};
</script>

<style scoped>
/* Design Tokens (scoped locally so this page works independently) */
.about-page {
  --brand-navy: #172554;
  --brand-blue: #2563eb;
  --brand-blue-soft: #eff6ff;
  --brand-navy-soft: #e2e8f0;
  --bg-page: #f8fafc;
  --bg-card: #ffffff;
  --text-primary: #1e293b;
  --text-secondary: #64748b;
  --text-muted: #475569;
  --border-subtle: #e2e8f0;
  --success: #16a34a;
  --radius-card: 16px;
  --radius-media: 16px;
  --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.04), 0 4px 12px rgba(15, 23, 42, 0.04);
  --shadow-md: 0 10px 30px rgba(15, 23, 42, 0.07);

  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
    'Helvetica Neue', Arial, sans-serif;
  color: var(--text-primary);
  background-color: var(--bg-page);
  overflow-x: hidden;
}

/* Surfaces & Section Rhythm */
.page-section {
  padding: 5rem 0;
}

.bg-white-surface {
  background-color: var(--bg-card);
}

.bg-light-surface {
  background-color: var(--bg-page);
}

.border-y-subtle {
  border-top: 1px solid var(--border-subtle);
  border-bottom: 1px solid var(--border-subtle);
}

/* Hero Section */
.hero-section {
  position: relative;
  min-height: 410px;
  display: flex;
  align-items: center;
  padding: 5rem 0 6.25rem;
  background-color: var(--brand-navy);
  overflow: hidden;
}

.hero-bg-image {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center;
  opacity: 0.45;
}

.hero-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(
    105deg,
    rgba(23, 37, 84, 0.94) 0%,
    rgba(23, 37, 84, 0.8) 55%,
    rgba(23, 37, 84, 0.55) 100%
  );
}

.hero-content {
  position: relative;
  z-index: 2;
}

.hero-eyebrow {
  display: inline-block;
  font-size: 0.75rem;
  font-weight: 600;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #bfdbfe;
  background-color: rgba(37, 99, 235, 0.28);
  border: 1px solid rgba(191, 219, 254, 0.28);
  padding: 0.35rem 0.85rem;
  border-radius: 999px;
  margin-bottom: 1.25rem;
}

.hero-title {
  font-size: clamp(2rem, 4vw, 3rem);
  font-weight: 700;
  line-height: 1.15;
  letter-spacing: -0.025em;
  color: #ffffff;
  margin-bottom: 1rem;
}

.hero-subtitle {
  font-size: clamp(1rem, 1.5vw, 1.125rem);
  line-height: 1.65;
  color: #e2e8f0;
  max-width: 580px;
  margin-bottom: 1.75rem;
}

.hero-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 0.75rem 1.5rem;
}

.hero-tag {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  font-size: 0.9rem;
  font-weight: 500;
  color: #f1f5f9;
}

.hero-tag i {
  color: #4ade80;
  font-size: 0.95rem;
}

/* Highlights Strip */
.highlights-section {
  position: relative;
  z-index: 3;
  background: linear-gradient(
    to bottom,
    transparent 0%,
    transparent 42%,
    var(--bg-card) 42%,
    var(--bg-card) 100%
  );
  margin-top: -3.25rem;
  padding-bottom: 1rem;
}

.highlights-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  padding: 1.75rem 2rem;
  box-shadow: var(--shadow-md);
}

.highlight-item {
  display: flex;
  align-items: flex-start;
  gap: 0.85rem;
}

.highlight-icon {
  flex-shrink: 0;
  width: 38px;
  height: 38px;
  border-radius: 10px;
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.05rem;
}

.highlight-title {
  font-size: 0.95rem;
  font-weight: 600;
  color: var(--text-primary);
  margin: 0 0 0.25rem;
}

.highlight-text {
  font-size: 0.83rem;
  line-height: 1.45;
  color: var(--text-secondary);
  margin: 0;
}

/* Shared Section Typography */
.section-header {
  max-width: 620px;
  margin: 0 auto 3rem;
}

.section-eyebrow {
  display: inline-block;
  font-size: 0.78rem;
  font-weight: 600;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--brand-blue);
  margin-bottom: 0.6rem;
}

.section-title {
  font-size: clamp(1.6rem, 2.8vw, 2.15rem);
  font-weight: 700;
  line-height: 1.25;
  letter-spacing: -0.02em;
  color: var(--brand-navy);
  margin-bottom: 0.85rem;
}

.section-subtitle {
  font-size: 1rem;
  line-height: 1.6;
  color: var(--text-secondary);
  margin-bottom: 0;
}

.section-copy {
  font-size: 0.98rem;
  line-height: 1.7;
  color: var(--text-muted);
}

/* Who We Are Media & Pillars */
.story-media-frame {
  position: relative;
  border-radius: var(--radius-media);
  overflow: hidden;
  border: 1px solid var(--border-subtle);
  background-color: var(--brand-navy-soft);
  box-shadow: var(--shadow-md);
  aspect-ratio: 4 / 3;
}

.story-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

.media-caption {
  position: absolute;
  left: 1rem;
  bottom: 1rem;
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  background-color: rgba(255, 255, 255, 0.94);
  color: var(--brand-navy);
  font-size: 0.82rem;
  font-weight: 600;
  padding: 0.45rem 0.85rem;
  border-radius: 999px;
  box-shadow: 0 4px 12px rgba(15, 23, 42, 0.14);
}

.media-caption i {
  color: var(--brand-blue);
}

.pillar-list {
  display: flex;
  flex-direction: column;
  gap: 1.1rem;
}

.pillar-item {
  display: flex;
  align-items: flex-start;
  gap: 0.95rem;
}

.pillar-icon {
  flex-shrink: 0;
  width: 36px;
  height: 36px;
  border-radius: 10px;
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1rem;
  margin-top: 0.1rem;
}

.pillar-title {
  display: block;
  font-size: 0.95rem;
  font-weight: 600;
  color: var(--text-primary);
  margin-bottom: 0.15rem;
}

.pillar-text {
  font-size: 0.9rem;
  line-height: 1.5;
  color: var(--text-secondary);
  margin: 0;
}

/* Feature Cards (What We Offer) */
.feature-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  padding: 2rem 1.75rem;
  box-shadow: var(--shadow-sm);
  transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
}

.feature-card:hover {
  transform: translateY(-3px);
  box-shadow: var(--shadow-md);
  border-color: #cbd5e1;
}

.feature-icon-box {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 1.35rem;
  margin-bottom: 1.25rem;
}

.card-heading {
  font-size: 1.1rem;
  font-weight: 600;
  color: var(--text-primary);
  margin-bottom: 0.6rem;
}

.card-text {
  font-size: 0.93rem;
  line-height: 1.6;
  color: var(--text-secondary);
  margin-bottom: 0;
}

/* Steps (How It Works) */
.step-card {
  background-color: var(--bg-page);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  padding: 1.75rem;
}

.step-number {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 0.8rem;
  font-weight: 700;
  letter-spacing: 0.04em;
  color: var(--brand-navy);
  background-color: #e2e8f0;
  padding: 0.3rem 0.65rem;
  border-radius: 8px;
  margin-bottom: 1rem;
}

/* Mission & Vision Cards */
.principle-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  padding: 2.25rem 2rem;
  box-shadow: var(--shadow-sm);
  border-top-width: 4px;
  border-top-style: solid;
}

.mission-accent {
  border-top-color: var(--brand-navy);
}

.vision-accent {
  border-top-color: var(--brand-blue);
}

.principle-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 1.35rem;
  margin-bottom: 1.25rem;
}

.mission-icon {
  background-color: #eef2ff;
  color: var(--brand-navy);
}

.vision-icon {
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
}

.principle-heading {
  font-size: 1.25rem;
  font-weight: 700;
  color: var(--brand-navy);
  margin-bottom: 0.7rem;
}

/* Closing Banner */
.closing-section {
  padding: 0 0 5rem;
}

.closing-banner {
  background: linear-gradient(120deg, #172554 0%, #1e3a8a 100%);
  border-radius: var(--radius-card);
  padding: 2.5rem 2.75rem;
  box-shadow: var(--shadow-md);
}

.closing-title {
  font-size: clamp(1.35rem, 2.2vw, 1.7rem);
  font-weight: 700;
  color: #ffffff;
  letter-spacing: -0.015em;
  margin-bottom: 0.5rem;
}

.closing-text {
  font-size: 0.96rem;
  line-height: 1.6;
  color: #dbeafe;
  max-width: 560px;
}

.role-badge {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.88rem;
  font-weight: 600;
  color: #ffffff;
  background-color: rgba(255, 255, 255, 0.12);
  border: 1px solid rgba(255, 255, 255, 0.22);
  padding: 0.65rem 1.15rem;
  border-radius: 999px;
}

.role-badge i {
  color: #4ade80;
}

/* Responsive Adjustments */
@media (max-width: 991.98px) {
  .page-section {
    padding: 3.75rem 0;
  }

  .hero-section {
    min-height: 360px;
    padding: 4rem 0 4.5rem;
  }

  .highlights-section {
    background: var(--bg-card);
    margin-top: 0;
    padding: 1.75rem 0 0.5rem;
  }

  .highlights-card {
    padding: 1.5rem;
    box-shadow: var(--shadow-sm);
  }
}

@media (max-width: 767.98px) {
  .page-section {
    padding: 3.25rem 0;
  }

  .hero-section {
    min-height: 320px;
    padding: 3.5rem 0 3.75rem;
  }

  .highlights-card {
    padding: 1.25rem;
  }

  .highlight-item {
    flex-direction: column;
    gap: 0.6rem;
  }

  .closing-section {
    padding-bottom: 3.5rem;
  }

  .closing-banner {
    padding: 1.75rem 1.5rem;
  }

  .section-header {
    margin-bottom: 2.25rem;
  }
}
</style>