<template>
  <div class="home-wrapper">
    <Navbar />

    <main class="home-page">
      <!-- HERO CAROUSEL SECTION -->
      <section class="hero-section">
        <div
          id="carouselExampleAutoplaying"
          class="carousel slide hero-carousel"
          data-bs-ride="carousel"
          data-bs-interval="2000"
        >
          <div class="carousel-indicators hero-indicators">
            <button
              type="button"
              data-bs-target="#carouselExampleAutoplaying"
              data-bs-slide-to="0"
              class="active"
              aria-current="true"
              aria-label="Slide 1"
            ></button>
            <button
              type="button"
              data-bs-target="#carouselExampleAutoplaying"
              data-bs-slide-to="1"
              aria-label="Slide 2"
            ></button>
            <button
              type="button"
              data-bs-target="#carouselExampleAutoplaying"
              data-bs-slide-to="2"
              aria-label="Slide 3"
            ></button>
          </div>

          <div class="carousel-inner">
            <div class="carousel-item active">
              <img
                src="../assets/car-3.jpg"
                class="d-block w-100 hero-img"
                alt="Slide 1"
              />
            </div>
            <div class="carousel-item">
              <img
                src="../assets/car-2.jpg"
                class="d-block w-100 hero-img"
                alt="Slide 2"
              />
            </div>
            <div class="carousel-item">
              <img
                src="../assets/park-3.jpg"
                class="d-block w-100 hero-img"
                alt="Slide 3"
              />
            </div>
          </div>

          <!-- Navy Gradient Overlay -->
          <div class="hero-overlay" aria-hidden="true"></div>

          <!-- Static Readable Headline Layer -->
          <div class="hero-content-layer">
            <div class="container">
              <div class="row">
                <div class="col-lg-8 col-xl-7 hero-text-box">
                  <span class="hero-eyebrow">Smart Vehicle Parking</span>
                  <h1 class="hero-title">
                    Find an open parking spot before you drive out.
                  </h1>
                  <p class="hero-subtitle">
                    Check nearby lots, see which spaces are free, and reserve
                    your spot in just a few clicks—whether you need an hour or a
                    few days.
                  </p>

                  <div class="hero-actions">
                    <a href="#parking-options" class="btn btn-hero-primary">
                      See parking options
                      <i class="bi bi-arrow-down ms-2"></i>
                    </a>
                    <a href="#how-it-works" class="btn btn-hero-secondary">
                      How it works
                    </a>
                  </div>

                  <div class="hero-tags">
                    <span class="hero-tag">
                      <i class="bi bi-check-circle-fill"></i>
                      Live spot counts
                    </span>
                    <span class="hero-tag">
                      <i class="bi bi-check-circle-fill"></i>
                      Advance booking
                    </span>
                    <span class="hero-tag">
                      <i class="bi bi-check-circle-fill"></i>
                      Clear hourly rates
                    </span>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <button
            class="carousel-control-prev hero-control"
            type="button"
            data-bs-target="#carouselExampleAutoplaying"
            data-bs-slide="prev"
          >
            <span class="hero-control-circle">
              <span
                class="carousel-control-prev-icon"
                aria-hidden="true"
              ></span>
            </span>
            <span class="visually-hidden">Previous</span>
          </button>

          <button
            class="carousel-control-next hero-control"
            type="button"
            data-bs-target="#carouselExampleAutoplaying"
            data-bs-slide="next"
          >
            <span class="hero-control-circle">
              <span
                class="carousel-control-next-icon"
                aria-hidden="true"
              ></span>
            </span>
            <span class="visually-hidden">Next</span>
          </button>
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
                    <i class="bi bi-geo-alt"></i>
                  </div>
                  <div>
                    <h2 class="highlight-title">Nearby lots</h2>
                    <p class="highlight-text">
                      Search locations by name, area, or pin code.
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
                    <h2 class="highlight-title">Easy booking</h2>
                    <p class="highlight-text">
                      Reserve ahead so a space is ready when you arrive.
                    </p>
                  </div>
                </div>
              </div>

              <div class="col-6 col-lg-3">
                <div class="highlight-item">
                  <div class="highlight-icon">
                    <i class="bi bi-clock"></i>
                  </div>
                  <div>
                    <h2 class="highlight-title">Clear pricing</h2>
                    <p class="highlight-text">
                      See hourly rates up front before confirming.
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
                    <h2 class="highlight-title">Simple logs</h2>
                    <p class="highlight-text">
                      Check past bookings and summaries anytime.
                    </p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- HOW IT WORKS SECTION -->
      <section id="how-it-works" class="page-section bg-white-surface">
        <div class="container">
          <div class="section-header text-center">
            <span class="section-eyebrow">How It Works</span>
            <h2 class="section-title">Three simple steps to park</h2>
            <p class="section-subtitle mx-auto">
              No circling the block or guessing which lots are full.
            </p>
          </div>

          <div class="row g-4 justify-content-center">
            <div class="col-md-4">
              <div class="step-card h-100">
                <span class="step-number">01</span>
                <div class="step-icon-frame mx-auto">
                  <img
                    src="../assets/look.avif"
                    class="step-icon"
                    alt="Search"
                  />
                </div>
                <h3 class="step-heading">Look</h3>
                <p class="step-text mb-0">
                  Find nearby parking lots and check open spaces before you
                  leave.
                </p>
              </div>
            </div>

            <div class="col-md-4">
              <div class="step-card h-100">
                <span class="step-number">02</span>
                <div class="step-icon-frame mx-auto">
                  <img
                    src="../assets/book.avif"
                    class="step-icon"
                    alt="Reserve"
                  />
                </div>
                <h3 class="step-heading">Book</h3>
                <p class="step-text mb-0">
                  Pick a convenient spot and reserve it in advance with clear
                  timing.
                </p>
              </div>
            </div>

            <div class="col-md-4">
              <div class="step-card h-100">
                <span class="step-number">03</span>
                <div class="step-icon-frame mx-auto">
                  <img
                    src="../assets/park.avif"
                    class="step-icon"
                    alt="Park"
                  />
                </div>
                <h3 class="step-heading">Park</h3>
                <p class="step-text mb-0">
                  Arrive at the lot, check in your car, and wrap up easily when
                  you leave.
                </p>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- PARKING OPTIONS SECTION -->
      <section id="parking-options" class="page-section bg-light-surface">
        <div class="container">
          <div class="section-header text-center">
            <span class="section-eyebrow">Parking Options</span>
            <h2 class="section-title">A fit for every kind of trip</h2>
            <p class="section-subtitle mx-auto">
              Whether you are stopping in for errands, heading to work, or
              leaving town, choose the setup that suits your schedule.
            </p>
          </div>

          <div class="feature-stack">
            <!-- FEATURE 1: HOURLY -->
            <article class="feature-card">
              <div class="row g-0 align-items-center">
                <div class="col-lg-6">
                  <div class="feature-copy">
                    <span class="option-pill">
                      <i class="bi bi-clock"></i>
                      Short trips
                    </span>
                    <h3 class="feature-heading">
                      Parking by the Hour.
                      <span class="heading-accent"
                        >Great for quick stops.</span
                      >
                    </h3>
                    <p class="feature-text">
                      Ideal when you only need a spot for a few hours. Whether
                      you are out shopping, meeting a friend, or running an
                      errand, book ahead and pay only for the time you use.
                    </p>
                    <ul class="feature-points list-unstyled mb-0">
                      <li>
                        <i class="bi bi-check2"></i>
                        <span>Clear hourly rate shown up front</span>
                      </li>
                      <li>
                        <i class="bi bi-check2"></i>
                        <span>Quick check-in and release from your dashboard</span>
                      </li>
                      <li>
                        <i class="bi bi-check2"></i>
                        <span>Final cost calculated when you check out</span>
                      </li>
                    </ul>
                  </div>
                </div>
                <div class="col-lg-6">
                  <div class="feature-media-wrap">
                    <img
                      src="../assets/park-1.jpg"
                      class="feature-img"
                      alt="Feature 1"
                    />
                  </div>
                </div>
              </div>
            </article>

            <!-- FEATURE 2: DAILY / COMMUTER -->
            <article class="feature-card">
              <div class="row g-0 align-items-center">
                <div class="col-lg-6 order-lg-2">
                  <div class="feature-copy">
                    <span class="option-pill">
                      <i class="bi bi-calendar-check"></i>
                      Daily commuters
                    </span>
                    <h3 class="feature-heading">
                      Your Daily Spot, Sorted.
                      <span class="heading-accent"
                        >Made for regular trips.</span
                      >
                    </h3>
                    <p class="feature-text">
                      If you drive to the same area every day for work or class,
                      skip the morning hunt. Keep track of favorite lots and
                      book reliable slots around your daily routine.
                    </p>
                    <ul class="feature-points list-unstyled mb-0">
                      <li>
                        <i class="bi bi-check2"></i>
                        <span>Simple repeat visits to familiar lots</span>
                      </li>
                      <li>
                        <i class="bi bi-check2"></i>
                        <span>Full history of your weekday sessions</span>
                      </li>
                      <li>
                        <i class="bi bi-check2"></i>
                        <span>Less stress during peak morning hours</span>
                      </li>
                    </ul>
                  </div>
                </div>
                <div class="col-lg-6 order-lg-1">
                  <div class="feature-media-wrap">
                    <img
                      src="../assets/park-3.jpg"
                      class="feature-img"
                      alt="Feature 2"
                    />
                  </div>
                </div>
              </div>
            </article>

            <!-- FEATURE 3: LONG-TERM -->
            <article class="feature-card">
              <div class="row g-0 align-items-center">
                <div class="col-lg-6">
                  <div class="feature-copy">
                    <span class="option-pill">
                      <i class="bi bi-shield-check"></i>
                      Extended stays
                    </span>
                    <h3 class="feature-heading">
                      Long-Term, 24/7 Access.
                      <span class="heading-accent"
                        >When you are away.</span
                      >
                    </h3>
                    <p class="feature-text">
                      Heading out of town or need a safe place to leave your car
                      for a few days? Pick a dedicated parking lot with
                      round-the-clock access and keep every detail saved in your
                      account.
                    </p>
                    <ul class="feature-points list-unstyled mb-0">
                      <li>
                        <i class="bi bi-check2"></i>
                        <span>Round-the-clock spot monitoring</span>
                      </li>
                      <li>
                        <i class="bi bi-check2"></i>
                        <span>Booking dates and times stored in one view</span>
                      </li>
                      <li>
                        <i class="bi bi-check2"></i>
                        <span>Peace of mind while you travel</span>
                      </li>
                    </ul>
                  </div>
                </div>
                <div class="col-lg-6">
                  <div class="feature-media-wrap">
                    <img
                      src="../assets/park-1.jpg"
                      class="feature-img feature-img-alt"
                      alt="Feature 3"
                    />
                  </div>
                </div>
              </div>
            </article>
          </div>
        </div>
      </section>

      <!-- EVERYDAY BENEFITS BAND -->
      <section class="page-section bg-white-surface border-y-subtle">
        <div class="container">
          <div class="section-header text-center">
            <span class="section-eyebrow">Built for Everyday Use</span>
            <h2 class="section-title">Everything stays organized</h2>
            <p class="section-subtitle mx-auto">
              Clear screens for drivers on the road and lot admins managing
              spaces behind the scenes.
            </p>
          </div>

          <div class="row g-4">
            <div class="col-sm-6 col-lg-3">
              <div class="benefit-card h-100">
                <div class="benefit-icon">
                  <i class="bi bi-car-front-fill"></i>
                </div>
                <h3 class="benefit-heading">Spot tracking</h3>
                <p class="benefit-text mb-0">
                  See free and occupied counts before you book a space.
                </p>
              </div>
            </div>

            <div class="col-sm-6 col-lg-3">
              <div class="benefit-card h-100">
                <div class="benefit-icon">
                  <i class="bi bi-layers"></i>
                </div>
                <h3 class="benefit-heading">Booking history</h3>
                <p class="benefit-text mb-0">
                  Review past check-ins, check-outs, and final bills anytime.
                </p>
              </div>
            </div>

            <div class="col-sm-6 col-lg-3">
              <div class="benefit-card h-100">
                <div class="benefit-icon">
                  <i class="bi bi-phone"></i>
                </div>
                <h3 class="benefit-heading">Works on any screen</h3>
                <p class="benefit-text mb-0">
                  Easy to use on a laptop at home or on your phone at the gate.
                </p>
              </div>
            </div>

            <div class="col-sm-6 col-lg-3">
              <div class="benefit-card h-100">
                <div class="benefit-icon">
                  <i class="bi bi-grid"></i>
                </div>
                <h3 class="benefit-heading">Admin controls</h3>
                <p class="benefit-text mb-0">
                  Add lots, adjust spots, and view usage summaries in one place.
                </p>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- CLOSING BAND -->
      <section class="closing-section bg-white-surface">
        <div class="container">
          <div class="closing-banner">
            <div class="row align-items-center g-3">
              <div class="col-lg-8">
                <h2 class="closing-title">
                  Spend less time looking for parking.
                </h2>
                <p class="closing-text mb-0">
                  Use the navigation bar above to sign in, browse available
                  parking lots, or manage your reservations.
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
  name: 'Home',
  components: {
    Navbar,
    Footer
  }
};
</script>

<style scoped>
/* Shell & Design Tokens */
.home-wrapper {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: #f8fafc;
}

.home-page {
  --brand-navy: #172554;
  --brand-blue: #2563eb;
  --brand-blue-hover: #1d4ed8;
  --brand-blue-soft: #eff6ff;
  --bg-page: #f8fafc;
  --bg-card: #ffffff;
  --text-primary: #1e293b;
  --text-secondary: #64748b;
  --text-muted: #475569;
  --border-subtle: #e2e8f0;
  --success: #16a34a;
  --radius-card: 16px;
  --radius-btn: 10px;
  --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.04), 0 4px 14px rgba(15, 23, 42, 0.04);
  --shadow-md: 0 10px 30px rgba(15, 23, 42, 0.08);

  flex: 1;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
    'Helvetica Neue', Arial, sans-serif;
  color: var(--text-primary);
  background-color: var(--bg-page);
  overflow-x: hidden;
  scroll-behavior: smooth;
}

/* Surface Helpers */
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
}

/* Hero Carousel */
.hero-section {
  position: relative;
  background-color: var(--brand-navy);
}

.hero-carousel {
  position: relative;
  overflow: hidden;
}

.hero-img {
  height: 510px;
  width: 100%;
  object-fit: cover;
  object-position: center;
  background-color: var(--brand-navy);
}

.hero-overlay {
  position: absolute;
  inset: 0;
  z-index: 2;
  pointer-events: none;
  background: linear-gradient(
    105deg,
    rgba(23, 37, 84, 0.92) 0%,
    rgba(23, 37, 84, 0.78) 52%,
    rgba(23, 37, 84, 0.48) 100%
  );
}

.hero-content-layer {
  position: absolute;
  inset: 0;
  z-index: 3;
  display: flex;
  align-items: center;
  padding-bottom: 3.5rem;
  pointer-events: none;
}

.hero-text-box {
  pointer-events: auto;
  padding-left: 1.5rem;
  padding-right: 1.5rem;
}

.hero-eyebrow {
  display: inline-block;
  font-size: 0.75rem;
  font-weight: 600;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #bfdbfe;
  background-color: rgba(37, 99, 235, 0.32);
  border: 1px solid rgba(191, 219, 254, 0.3);
  padding: 0.34rem 0.85rem;
  border-radius: 999px;
  margin-bottom: 1.15rem;
}

.hero-title {
  font-size: clamp(1.95rem, 4vw, 3.05rem);
  font-weight: 700;
  line-height: 1.14;
  letter-spacing: -0.025em;
  color: #ffffff;
  margin-bottom: 0.95rem;
}

.hero-subtitle {
  font-size: clamp(0.96rem, 1.45vw, 1.1rem);
  line-height: 1.6;
  color: #e2e8f0;
  max-width: 560px;
  margin-bottom: 1.6rem;
}

.hero-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 0.75rem;
  margin-bottom: 1.55rem;
}

.btn-hero-primary {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 44px;
  padding: 0.6rem 1.4rem;
  font-size: 0.92rem;
  font-weight: 600;
  color: #ffffff;
  background-color: var(--brand-blue);
  border: 1px solid var(--brand-blue);
  border-radius: var(--radius-btn);
  box-shadow: 0 4px 12px rgba(37, 99, 235, 0.35);
  transition: background-color 0.15s ease, border-color 0.15s ease,
    transform 0.15s ease;
}

.btn-hero-primary:hover {
  background-color: var(--brand-blue-hover);
  border-color: var(--brand-blue-hover);
  color: #ffffff;
  transform: translateY(-1px);
}

.btn-hero-secondary {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 44px;
  padding: 0.6rem 1.35rem;
  font-size: 0.92rem;
  font-weight: 600;
  color: #f8fafc;
  background-color: rgba(255, 255, 255, 0.12);
  border: 1px solid rgba(255, 255, 255, 0.3);
  border-radius: var(--radius-btn);
  transition: background-color 0.15s ease, border-color 0.15s ease;
}

.btn-hero-secondary:hover {
  background-color: rgba(255, 255, 255, 0.22);
  border-color: rgba(255, 255, 255, 0.45);
  color: #ffffff;
}

.hero-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 0.65rem 1.4rem;
}

.hero-tag {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  font-size: 0.88rem;
  font-weight: 500;
  color: #f1f5f9;
}

.hero-tag i {
  color: #4ade80;
  font-size: 0.92rem;
}

/* Carousel Controls & Indicators */
.hero-indicators {
  z-index: 4;
  margin-bottom: 4.35rem;
}

.hero-indicators button {
  width: 24px;
  height: 4px;
  border-radius: 999px;
  background-color: rgba(255, 255, 255, 0.45);
  border: 0;
  opacity: 1;
  transition: width 0.2s ease, background-color 0.2s ease;
}

.hero-indicators button.active {
  width: 36px;
  background-color: #ffffff;
}

.hero-control {
  z-index: 4;
  width: 64px;
  opacity: 0.85;
  transition: opacity 0.15s ease;
}

.hero-control:hover {
  opacity: 1;
}

.hero-control-circle {
  width: 42px;
  height: 42px;
  border-radius: 50%;
  background-color: rgba(15, 23, 42, 0.42);
  border: 1px solid rgba(255, 255, 255, 0.28);
  display: flex;
  align-items: center;
  justify-content: center;
  transition: background-color 0.15s ease;
}

.hero-control:hover .hero-control-circle {
  background-color: rgba(23, 37, 84, 0.78);
}

.hero-control-circle .carousel-control-prev-icon,
.hero-control-circle .carousel-control-next-icon {
  width: 1.15rem;
  height: 1.15rem;
}

/* Highlights Strip */
.highlights-section {
  position: relative;
  z-index: 5;
  background: linear-gradient(
    to bottom,
    transparent 0%,
    transparent 42%,
    var(--bg-card) 42%,
    var(--bg-card) 100%
  );
  margin-top: -3.25rem;
  padding-bottom: 0.75rem;
}

.highlights-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  padding: 1.7rem 2rem;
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
  font-size: 0.94rem;
  font-weight: 600;
  color: var(--text-primary);
  margin: 0 0 0.22rem;
}

.highlight-text {
  font-size: 0.82rem;
  line-height: 1.45;
  color: var(--text-secondary);
  margin: 0;
}

/* Shared Section Headers */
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
  margin-bottom: 0.55rem;
}

.section-title {
  font-size: clamp(1.6rem, 2.8vw, 2.15rem);
  font-weight: 700;
  line-height: 1.25;
  letter-spacing: -0.02em;
  color: var(--brand-navy);
  margin-bottom: 0.75rem;
}

.section-subtitle {
  font-size: 0.98rem;
  line-height: 1.6;
  color: var(--text-secondary);
  margin-bottom: 0;
}

/* How It Works Cards */
.step-card {
  position: relative;
  text-align: center;
  background-color: var(--bg-page);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  padding: 2rem 1.75rem;
  box-shadow: var(--shadow-sm);
  transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
}

.step-card:hover {
  transform: translateY(-3px);
  box-shadow: var(--shadow-md);
  border-color: #cbd5e1;
}

.step-number {
  position: absolute;
  top: 1.1rem;
  left: 1.15rem;
  font-size: 0.74rem;
  font-weight: 700;
  letter-spacing: 0.04em;
  color: var(--brand-navy);
  background-color: #e2e8f0;
  padding: 0.25rem 0.6rem;
  border-radius: 7px;
}

.step-icon-frame {
  width: 108px;
  height: 108px;
  border-radius: 20px;
  background-color: #ffffff;
  border: 1px solid var(--border-subtle);
  padding: 0.75rem;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-top: 0.65rem;
  margin-bottom: 1.25rem;
  box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
}

.step-icon {
  max-width: 100%;
  max-height: 100%;
  width: auto;
  height: auto;
  object-fit: contain;
  transition: transform 0.2s ease;
}

.step-card:hover .step-icon {
  transform: scale(1.06);
}

.step-heading {
  font-size: 1.18rem;
  font-weight: 700;
  color: var(--brand-navy);
  margin-bottom: 0.45rem;
}

.step-text {
  font-size: 0.92rem;
  line-height: 1.55;
  color: var(--text-secondary);
}

/* Featurette Cards (Parking Options) */
.feature-stack {
  display: flex;
  flex-direction: column;
  gap: 2rem;
}

.feature-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: 20px;
  overflow: hidden;
  box-shadow: var(--shadow-sm);
  transition: box-shadow 0.2s ease, border-color 0.2s ease;
}

.feature-card:hover {
  box-shadow: var(--shadow-md);
  border-color: #cbd5e1;
}

.feature-copy {
  padding: 2.5rem 2.75rem;
}

.option-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.42rem;
  font-size: 0.76rem;
  font-weight: 600;
  color: var(--brand-blue);
  background-color: var(--brand-blue-soft);
  border: 1px solid #bfdbfe;
  padding: 0.28rem 0.75rem;
  border-radius: 999px;
  margin-bottom: 1rem;
}

.feature-heading {
  font-size: clamp(1.38rem, 2.2vw, 1.75rem);
  font-weight: 700;
  line-height: 1.25;
  letter-spacing: -0.015em;
  color: var(--brand-navy);
  margin-bottom: 0.85rem;
  word-break: break-word;
}

.heading-accent {
  display: block;
  color: var(--brand-blue);
  font-weight: 600;
  font-size: 0.86em;
  margin-top: 0.2rem;
}

.feature-text {
  font-size: 0.96rem;
  line-height: 1.65;
  color: var(--text-muted);
  margin-bottom: 1.25rem;
}

.feature-points {
  display: flex;
  flex-direction: column;
  gap: 0.55rem;
}

.feature-points li {
  display: flex;
  align-items: flex-start;
  gap: 0.55rem;
  font-size: 0.9rem;
  line-height: 1.45;
  color: #334155;
}

.feature-points i {
  color: var(--success);
  font-size: 1.05rem;
  line-height: 1.2;
  flex-shrink: 0;
}

.feature-media-wrap {
  width: 100%;
  height: 100%;
  min-height: 290px;
  aspect-ratio: 4 / 3;
  background-color: #e2e8f0;
  overflow: hidden;
}

.feature-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center;
  display: block;
  transition: transform 0.35s ease;
}

.feature-img-alt {
  object-position: left center;
}

.feature-card:hover .feature-img {
  transform: scale(1.03);
}

/* Everyday Benefits Grid */
.benefit-card {
  background-color: var(--bg-page);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  padding: 1.6rem 1.45rem;
  transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

.benefit-card:hover {
  border-color: #cbd5e1;
  box-shadow: var(--shadow-sm);
}

.benefit-icon {
  width: 44px;
  height: 44px;
  border-radius: 11px;
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 1.2rem;
  margin-bottom: 1rem;
}

.benefit-heading {
  font-size: 1.02rem;
  font-weight: 600;
  color: var(--brand-navy);
  margin-bottom: 0.4rem;
}

.benefit-text {
  font-size: 0.88rem;
  line-height: 1.55;
  color: var(--text-secondary);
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
  margin-bottom: 0.45rem;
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

  .hero-img {
    height: 440px;
  }

  .hero-content-layer {
    padding-bottom: 2.25rem;
  }

  .hero-indicators {
    margin-bottom: 1.1rem;
  }

  .highlights-section {
    background: var(--bg-card);
    margin-top: 0;
    padding: 1.75rem 0 0.5rem;
  }

  .highlights-card {
    padding: 1.45rem;
    box-shadow: var(--shadow-sm);
  }

  .feature-copy {
    padding: 2rem 1.75rem;
  }

  .feature-media-wrap {
    min-height: 240px;
  }
}

@media (max-width: 767.98px) {
  .page-section {
    padding: 3.25rem 0;
  }

  .hero-img {
    height: 430px;
  }

  .hero-text-box {
    padding-left: 2.5rem;
    padding-right: 2.5rem;
  }

  .hero-control {
    width: 44px;
  }

  .hero-control-circle {
    width: 34px;
    height: 34px;
  }

  .highlight-item {
    flex-direction: column;
    gap: 0.55rem;
  }

  .section-header {
    margin-bottom: 2.25rem;
  }

  .closing-section {
    padding-bottom: 3.5rem;
  }

  .closing-banner {
    padding: 1.85rem 1.5rem;
  }
}

@media (max-width: 575.98px) {
  .hero-img {
    height: 560px;
  }

  .hero-content-layer {
    padding-top: 2rem;
    padding-bottom: 3rem;
  }

  .hero-text-box {
    padding-left: 2.25rem;
    padding-right: 2.25rem;
  }

  .hero-actions {
    flex-direction: column;
    align-items: stretch;
  }

  .hero-tags {
    gap: 0.45rem 1rem;
  }

  .hero-tag {
    font-size: 0.82rem;
  }

  .feature-copy {
    padding: 1.5rem 1.35rem;
  }

  .feature-media-wrap {
    min-height: 210px;
  }

  .highlights-card {
    padding: 1.25rem;
  }
}
</style>
