<template>
  <main class="not-found-page">
    <div class="container py-4 py-md-5">
      <section class="not-found-card mx-auto" aria-labelledby="not-found-title">
        <!-- Navy Visual Banner -->
        <div class="visual-banner" aria-hidden="true">
          <div class="banner-glow"></div>

          <div class="bay-graphic">
            <span class="error-digit">4</span>

            <div class="empty-bay">
              <span class="bay-corner bay-tl"></span>
              <span class="bay-corner bay-tr"></span>
              <span class="bay-corner bay-bl"></span>
              <span class="bay-corner bay-br"></span>

              <div class="bay-badge">
                <span class="bay-letter">P</span>
                <span class="bay-mark">
                  <i class="bi bi-question-lg"></i>
                </span>
              </div>
            </div>

            <span class="error-digit">4</span>
          </div>

          <p class="banner-caption mb-0">Looks like this spot is empty</p>
        </div>

        <!-- Card Body -->
        <div class="card-content text-center">
          <span class="eyebrow-pill mb-3">
            <i class="bi bi-exclamation-circle"></i>
            Error 404
          </span>

          <h1 id="not-found-title" class="page-title mb-2">
            Page not found.
          </h1>

          <p class="page-subtitle mx-auto mb-4">
            We couldn't find the page you're looking for. The link may be
            outdated, or the page might have moved.
          </p>

          <router-link to="/" class="btn btn-primary btn-home">
            <i class="bi bi-house-door me-2"></i>
            <span>Go to Home</span>
          </router-link>

          <!-- Static Helpful Tips -->
          <div class="tips-strip text-start mt-4">
            <div class="tip-row">
              <i class="bi bi-check-circle-fill"></i>
              <span>Check the web address for any small typos.</span>
            </div>
            <div class="tip-row mb-0">
              <i class="bi bi-check-circle-fill"></i>
              <span>Head back to the home page to find what you need.</span>
            </div>
          </div>
        </div>
      </section>

      <p class="page-footnote text-center mb-0">
        Need to check parking lots or bookings? Start from the home page.
      </p>
    </div>
  </main>
</template>

<script>
export default {
  name: 'notfound'
}
</script>

<style scoped>
/* Page Shell & Shared Design Tokens */
.not-found-page {
  --brand-navy: #172554;
  --brand-blue: #2563eb;
  --brand-blue-hover: #1d4ed8;
  --brand-blue-soft: #eff6ff;
  --bg-page: #f8fafc;
  --bg-card: #ffffff;
  --text-primary: #1e293b;
  --text-secondary: #64748b;
  --border-subtle: #e2e8f0;
  --success: #16a34a;
  --radius-card: 20px;
  --radius-btn: 10px;

  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
    'Helvetica Neue', Arial, sans-serif;
  color: var(--text-primary);
  background-color: var(--bg-page);
  background-image:
    radial-gradient(circle at 12% 18%, rgba(37, 99, 235, 0.06), transparent 42%),
    radial-gradient(circle at 88% 82%, rgba(23, 37, 84, 0.05), transparent 45%);
  overflow-x: hidden;
}

/* Main Card */
.not-found-card {
  width: 100%;
  max-width: 540px;
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  box-shadow:
    0 1px 2px rgba(15, 23, 42, 0.04),
    0 16px 40px rgba(15, 23, 42, 0.07);
  overflow: hidden;
}

/* Navy Visual Header Band */
.visual-banner {
  position: relative;
  padding: 2.5rem 1.5rem 1.9rem;
  text-align: center;
  background:
    radial-gradient(circle at 85% 15%, rgba(37, 99, 235, 0.45), transparent 56%),
    linear-gradient(155deg, #172554 0%, #1e3a8a 100%);
  overflow: hidden;
}

.banner-glow {
  position: absolute;
  inset: auto -20% -55% -20%;
  height: 140px;
  background: radial-gradient(ellipse at center, rgba(191, 219, 254, 0.16), transparent 70%);
  pointer-events: none;
}

.bay-graphic {
  position: relative;
  z-index: 1;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 1.15rem;
  margin-bottom: 1.1rem;
}

.error-digit {
  font-size: clamp(3.35rem, 9vw, 4.75rem);
  font-weight: 800;
  line-height: 1;
  letter-spacing: -0.04em;
  color: rgba(255, 255, 255, 0.94);
  font-variant-numeric: tabular-nums;
  text-shadow: 0 6px 20px rgba(15, 23, 42, 0.25);
}

.empty-bay {
  position: relative;
  width: 96px;
  height: 96px;
  border-radius: 18px;
  border: 1.5px dashed rgba(191, 219, 254, 0.42);
  background-color: rgba(255, 255, 255, 0.06);
  display: flex;
  align-items: center;
  justify-content: center;
}

.bay-corner {
  position: absolute;
  width: 12px;
  height: 12px;
  border-color: rgba(191, 219, 254, 0.7);
  border-style: solid;
}

.bay-tl {
  top: -1px;
  left: -1px;
  border-width: 2px 0 0 2px;
  border-top-left-radius: 16px;
}

.bay-tr {
  top: -1px;
  right: -1px;
  border-width: 2px 2px 0 0;
  border-top-right-radius: 16px;
}

.bay-bl {
  bottom: -1px;
  left: -1px;
  border-width: 0 0 2px 2px;
  border-bottom-left-radius: 16px;
}

.bay-br {
  bottom: -1px;
  right: -1px;
  border-width: 0 2px 2px 0;
  border-bottom-right-radius: 16px;
}

.bay-badge {
  position: relative;
  width: 58px;
  height: 58px;
  border-radius: 14px;
  background-color: rgba(255, 255, 255, 0.14);
  border: 1px solid rgba(255, 255, 255, 0.28);
  display: flex;
  align-items: center;
  justify-content: center;
}

.bay-letter {
  font-size: 1.9rem;
  font-weight: 800;
  line-height: 1;
  color: #ffffff;
}

.bay-mark {
  position: absolute;
  top: -8px;
  right: -8px;
  width: 24px;
  height: 24px;
  border-radius: 50%;
  background-color: var(--brand-blue);
  border: 2px solid #1e3a8a;
  color: #ffffff;
  font-size: 0.72rem;
  display: flex;
  align-items: center;
  justify-content: center;
}

.banner-caption {
  position: relative;
  z-index: 1;
  font-size: 0.84rem;
  font-weight: 500;
  color: #dbeafe;
  letter-spacing: 0.01em;
}

/* Card Body */
.card-content {
  padding: 2.15rem 2.25rem 2rem;
}

.eyebrow-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.76rem;
  font-weight: 600;
  color: var(--brand-blue);
  background-color: var(--brand-blue-soft);
  padding: 0.3rem 0.78rem;
  border-radius: 999px;
}

.page-title {
  font-size: clamp(1.55rem, 3vw, 1.95rem);
  font-weight: 700;
  line-height: 1.22;
  letter-spacing: -0.02em;
  color: var(--brand-navy);
}

.page-subtitle {
  font-size: 0.95rem;
  line-height: 1.6;
  color: var(--text-secondary);
  max-width: 390px;
}

/* Primary Button */
.btn-home {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 46px;
  min-width: 185px;
  padding: 0.65rem 1.65rem;
  font-size: 0.94rem;
  font-weight: 600;
  color: #ffffff;
  background-color: var(--brand-blue);
  border: 1px solid var(--brand-blue);
  border-radius: var(--radius-btn);
  box-shadow: 0 2px 6px rgba(37, 99, 235, 0.22);
  text-decoration: none;
  transition: background-color 0.15s ease, border-color 0.15s ease,
    box-shadow 0.15s ease, transform 0.15s ease;
}

.btn-home:hover,
.btn-home:focus-visible {
  background-color: var(--brand-blue-hover);
  border-color: var(--brand-blue-hover);
  color: #ffffff;
  box-shadow: 0 4px 12px rgba(37, 99, 235, 0.28);
  transform: translateY(-1px);
}

.btn-home:focus-visible {
  outline: none;
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.25);
}

/* Tips Strip */
.tips-strip {
  background-color: #f8fafc;
  border: 1px solid var(--border-subtle);
  border-radius: 12px;
  padding: 0.95rem 1.15rem;
}

.tip-row {
  display: flex;
  align-items: flex-start;
  gap: 0.6rem;
  font-size: 0.85rem;
  line-height: 1.5;
  color: #475569;
  margin-bottom: 0.5rem;
}

.tip-row i {
  color: var(--success);
  font-size: 0.85rem;
  margin-top: 0.2rem;
  flex-shrink: 0;
}

/* Quiet Footnote */
.page-footnote {
  margin-top: 1.15rem;
  font-size: 0.82rem;
  color: var(--text-secondary);
}

/* Responsive Adjustments */
@media (max-width: 575.98px) {
  .visual-banner {
    padding: 2rem 1.25rem 1.65rem;
  }

  .bay-graphic {
    gap: 0.8rem;
  }

  .empty-bay {
    width: 80px;
    height: 80px;
    border-radius: 15px;
  }

  .bay-badge {
    width: 48px;
    height: 48px;
    border-radius: 12px;
  }

  .bay-letter {
    font-size: 1.55rem;
  }

  .card-content {
    padding: 1.75rem 1.35rem 1.5rem;
  }

  .btn-home {
    width: 100%;
  }
}
</style>