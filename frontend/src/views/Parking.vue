<template>
  <div class="parking-lots-wrapper">
    <Navbar />

    <main class="parking-lots-page">
      <!-- HERO BANNER -->
      <section class="hero-banner">
        <img
          src="../assets/car-3.jpg"
          class="hero-bg-image"
          alt="Parking lot banner"
        />
        <div class="hero-overlay"></div>

        <div class="container hero-container">
          <div class="row align-items-center g-4 g-lg-5">
            <!-- LEFT COLUMN: Heading & Subtitle -->
            <div class="col-lg-6">
              <span class="hero-eyebrow">Browse Parking Lots</span>
              <h1 class="hero-title">Find a Parking Spot</h1>
              <p class="hero-subtitle mb-0">
                Check nearby lots, compare hourly rates, and see which spaces
                are open before you head out.
              </p>
            </div>

            <!-- RIGHT COLUMN: Search Bar & Quick Highlights -->
            <div class="col-lg-6">
              <div class="hero-right-panel">
                <!-- Hero Search Bar (uses existing searchQuery v-model) -->
                <div class="hero-search-card">
                  <label for="lotSearch" class="visually-hidden">
                    Search parking lots by name or location
                  </label>
                  <span class="hero-search-icon" aria-hidden="true">
                    <svg
                      width="20"
                      height="20"
                      viewBox="0 0 24 24"
                      fill="none"
                      stroke="currentColor"
                      stroke-width="2"
                      stroke-linecap="round"
                      stroke-linejoin="round"
                    >
                      <circle cx="11" cy="11" r="8"></circle>
                      <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
                    </svg>
                  </span>

                  <input
                    id="lotSearch"
                    v-model="searchQuery"
                    type="search"
                    class="hero-search-input"
                    placeholder="Search by lot name or location..."
                    autocomplete="off"
                  />

                  <button
                    v-if="searchQuery"
                    type="button"
                    class="hero-clear-btn"
                    @click="searchQuery = ''"
                    aria-label="Clear search"
                  >
                    <svg
                      width="15"
                      height="15"
                      viewBox="0 0 24 24"
                      fill="none"
                      stroke="currentColor"
                      stroke-width="2.2"
                      stroke-linecap="round"
                      stroke-linejoin="round"
                      aria-hidden="true"
                    >
                      <line x1="18" y1="6" x2="6" y2="18"></line>
                      <line x1="6" y1="6" x2="18" y2="18"></line>
                    </svg>
                    <span>Clear</span>
                  </button>
                </div>

                <!-- Quick Highlights Row -->
                <div class="hero-meta-tags">
                  <span>Live spot counts</span>
                  <span>Clear hourly rates</span>
                  <span>Instant booking</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- OVERLAPPING FEATURE STRIP (matches Home & About) -->
      <section class="highlights-strip-section" aria-label="Parking highlights">
        <div class="container">
          <div class="highlights-card">
            <div class="row g-3 g-lg-4">
              <div class="col-12 col-sm-6 col-lg-3">
                <div class="highlight-item">
                  <div class="highlight-icon" aria-hidden="true">
                    <svg
                      width="20"
                      height="20"
                      viewBox="0 0 24 24"
                      fill="none"
                      stroke="currentColor"
                      stroke-width="2"
                      stroke-linecap="round"
                      stroke-linejoin="round"
                    >
                      <path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0z"></path>
                      <circle cx="12" cy="10" r="3"></circle>
                    </svg>
                  </div>
                  <div class="min-w-0">
                    <h2 class="highlight-title">Live availability</h2>
                    <p class="highlight-text mb-0">
                      Check open spaces in each lot before you leave.
                    </p>
                  </div>
                </div>
              </div>

              <div class="col-12 col-sm-6 col-lg-3">
                <div class="highlight-item">
                  <div class="highlight-icon" aria-hidden="true">
                    <svg
                      width="20"
                      height="20"
                      viewBox="0 0 24 24"
                      fill="none"
                      stroke="currentColor"
                      stroke-width="2"
                      stroke-linecap="round"
                      stroke-linejoin="round"
                    >
                      <circle cx="11" cy="11" r="8"></circle>
                      <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
                    </svg>
                  </div>
                  <div class="min-w-0">
                    <h2 class="highlight-title">Quick search</h2>
                    <p class="highlight-text mb-0">
                      Filter lots right away by name or area.
                    </p>
                  </div>
                </div>
              </div>

              <div class="col-12 col-sm-6 col-lg-3">
                <div class="highlight-item">
                  <div class="highlight-icon" aria-hidden="true">
                    <svg
                      width="20"
                      height="20"
                      viewBox="0 0 24 24"
                      fill="none"
                      stroke="currentColor"
                      stroke-width="2"
                      stroke-linecap="round"
                      stroke-linejoin="round"
                    >
                      <path d="M20.59 13.41l-7.17 7.17a2 2 0 0 1-2.83 0L2 12V2h10l8.59 8.59a2 2 0 0 1 0 2.82z"></path>
                      <line x1="7" y1="7" x2="7.01" y2="7"></line>
                    </svg>
                  </div>
                  <div class="min-w-0">
                    <h2 class="highlight-title">Clear pricing</h2>
                    <p class="highlight-text mb-0">
                      See exact hourly rates upfront before booking.
                    </p>
                  </div>
                </div>
              </div>

              <div class="col-12 col-sm-6 col-lg-3">
                <div class="highlight-item">
                  <div class="highlight-icon" aria-hidden="true">
                    <svg
                      width="20"
                      height="20"
                      viewBox="0 0 24 24"
                      fill="none"
                      stroke="currentColor"
                      stroke-width="2"
                      stroke-linecap="round"
                      stroke-linejoin="round"
                    >
                      <rect x="3" y="4" width="18" height="18" rx="2" ry="2"></rect>
                      <line x1="16" y1="2" x2="16" y2="6"></line>
                      <line x1="8" y1="2" x2="8" y2="6"></line>
                      <line x1="3" y1="10" x2="21" y2="10"></line>
                    </svg>
                  </div>
                  <div class="min-w-0">
                    <h2 class="highlight-title">Easy booking</h2>
                    <p class="highlight-text mb-0">
                      Pick any open lot and confirm your spot quickly.
                    </p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- MAIN CONTENT -->
      <section class="page-content">
        <div class="container">
          <!-- LOADING STATE -->
          <div v-if="isLoading" class="state-card text-center">
            <div class="spinner-border state-spinner mb-3" role="status">
              <span class="visually-hidden">Loading...</span>
            </div>
            <h2 class="state-title">Loading parking lots...</h2>
            <p class="state-text mx-auto mb-0">
              Please wait while we check available spaces and rates.
            </p>
          </div>

          <!-- ERROR STATE -->
          <div v-else-if="errorMessage" class="state-card error-state-card">
            <div class="alert-banner alert-banner-danger" role="alert">
              <svg
                class="alert-icon"
                width="20"
                height="20"
                viewBox="0 0 24 24"
                fill="none"
                stroke="currentColor"
                stroke-width="2"
                stroke-linecap="round"
                stroke-linejoin="round"
                aria-hidden="true"
              >
                <path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"></path>
                <line x1="12" y1="9" x2="12" y2="13"></line>
                <line x1="12" y1="17" x2="12.01" y2="17"></line>
              </svg>
              <div>
                <strong class="alert-title">Could not load parking lots</strong>
                <p class="alert-text mb-0">{{ errorMessage }}</p>
              </div>
            </div>
            <p class="error-hint mb-0">
              Try refreshing the page in a moment or check your connection.
            </p>
          </div>

          <!-- RESULTS -->
          <template v-else>
            <!-- RESULTS BAR CARD (matches Search page) -->
            <div
              v-if="parkingLots.length > 0"
              class="results-bar mb-4"
            >
              <div class="results-left">
                <div class="results-count">
                  <span class="results-strong">
                    {{ filteredLots.length }}
                    {{
                      filteredLots.length === 1
                        ? 'parking lot'
                        : 'parking lots'
                    }}
                  </span>
                  <span v-if="searchQuery" class="results-muted">
                    matching "{{ searchQuery }}"
                  </span>
                  <span v-else class="results-muted">
                    listed across all areas
                  </span>
                </div>

                <span class="open-count-pill">
                  <span class="status-dot dot-open" aria-hidden="true"></span>
                  {{ parkingLots.filter(l => l.available_spots > 0).length }}
                  open now
                </span>
              </div>

              <button
                v-if="searchQuery"
                type="button"
                class="btn-bar-clear"
                @click="searchQuery = ''"
              >
                Clear search
              </button>
            </div>

            <!-- EMPTY STATE -->
            <div
              v-if="filteredLots.length === 0"
              class="state-card text-center"
            >
              <div class="empty-icon mx-auto mb-3" aria-hidden="true">
                <svg
                  v-if="searchQuery"
                  width="24"
                  height="24"
                  viewBox="0 0 24 24"
                  fill="none"
                  stroke="currentColor"
                  stroke-width="2"
                  stroke-linecap="round"
                  stroke-linejoin="round"
                >
                  <circle cx="11" cy="11" r="8"></circle>
                  <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
                </svg>
                <svg
                  v-else
                  width="24"
                  height="24"
                  viewBox="0 0 24 24"
                  fill="none"
                  stroke="currentColor"
                  stroke-width="2"
                  stroke-linecap="round"
                  stroke-linejoin="round"
                >
                  <rect x="3" y="11" width="18" height="7" rx="2"></rect>
                  <path d="M5 11l2-5h10l2 5"></path>
                  <circle cx="7.5" cy="18" r="1.5"></circle>
                  <circle cx="16.5" cy="18" r="1.5"></circle>
                </svg>
              </div>
              <h2 class="state-title">
                {{
                  searchQuery
                    ? 'No parking lots match your search'
                    : 'Sorry, no parking lots found.'
                }}
              </h2>
              <p class="state-text mx-auto mb-0">
                {{
                  searchQuery
                    ? 'Try a different lot name or area, or clear your search to see every listing.'
                    : 'There are no parking lots available right now. Please check back soon.'
                }}
              </p>
              <button
                v-if="searchQuery"
                type="button"
                class="btn btn-clear-search mt-4"
                @click="searchQuery = ''"
              >
                <svg
                  width="16"
                  height="16"
                  viewBox="0 0 24 24"
                  fill="none"
                  stroke="currentColor"
                  stroke-width="2"
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  class="me-2"
                  aria-hidden="true"
                >
                  <circle cx="12" cy="12" r="10"></circle>
                  <line x1="15" y1="9" x2="9" y2="15"></line>
                  <line x1="9" y1="9" x2="15" y2="15"></line>
                </svg>
                <span>Clear search</span>
              </button>
            </div>

            <!-- PARKING LOTS GRID -->
            <div v-else class="row g-4">
              <div
                v-for="lot in filteredLots"
                :key="lot.id"
                class="col-md-6 col-lg-4"
              >
                <article
                  class="card h-100 parking-lot-card"
                  :class="{ 'is-full': lot.available_spots === 0 }"
                >
                  <!-- Media with Deep Navy fallback for missing/broken URLs -->
                  <div class="lot-media-wrap">
                    <div class="lot-img-fallback" aria-hidden="true">
                      <div class="fallback-badge">P</div>
                      <span class="fallback-label">Parking Lot</span>
                    </div>

                    <img
                      v-if="lot.image_url"
                      :src="lot.image_url"
                      class="lot-img"
                      :alt="'Image of ' + lot.name"
                      @error="$event.target.style.display = 'none'"
                    />

                    <!-- Top-left Availability Pill -->
                    <span
                      class="card-status-badge"
                      :class="
                        lot.available_spots === 0
                          ? 'badge-full'
                          : lot.available_spots <= 5
                            ? 'badge-low'
                            : 'badge-open'
                      "
                    >
                      <span class="status-dot" aria-hidden="true"></span>
                      {{
                        lot.available_spots === 0
                          ? 'Full'
                          : lot.available_spots <= 5
                            ? 'Few spots left'
                            : 'Open'
                      }}
                    </span>
                  </div>

                  <!-- Card Body -->
                  <div class="lot-card-body d-flex flex-column flex-grow-1">
                    <h2 class="lot-title">{{ lot.name }}</h2>

                    <p class="lot-address mb-0">
                      <svg
                        class="lot-address-icon"
                        width="15"
                        height="15"
                        viewBox="0 0 24 24"
                        fill="none"
                        stroke="currentColor"
                        stroke-width="2"
                        stroke-linecap="round"
                        stroke-linejoin="round"
                        aria-hidden="true"
                      >
                        <path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0z"></path>
                        <circle cx="12" cy="10" r="3"></circle>
                      </svg>
                      <span>{{ lot.address }}</span>
                    </p>

                    <div class="lot-meta-row mt-auto">
                      <div class="price-block">
                        <span class="price-caption">Hourly rate</span>
                        <div class="price-value">
                          <span class="price-amount">₹{{ lot.price }}</span>
                          <span class="price-unit">/hr</span>
                        </div>
                      </div>

                      <div class="availability-block text-end">
                        <span
                          class="spots-pill"
                          :class="
                            lot.available_spots === 0
                              ? 'spots-full'
                              : lot.available_spots <= 5
                                ? 'spots-low'
                                : 'spots-open'
                          "
                        >
                          {{
                            lot.available_spots > 0
                              ? lot.available_spots === 1
                                ? '1 spot available'
                                : `${lot.available_spots} spots available`
                              : 'Full'
                          }}
                        </span>
                      </div>
                    </div>

                    <button
                      type="button"
                      class="btn btn-primary btn-book w-100"
                      :disabled="lot.available_spots === 0"
                      @click="goToBookingPage(lot.id)"
                    >
                      <span>Book Now</span>
                      <svg
                        v-if="lot.available_spots > 0"
                        width="16"
                        height="16"
                        viewBox="0 0 24 24"
                        fill="none"
                        stroke="currentColor"
                        stroke-width="2.2"
                        stroke-linecap="round"
                        stroke-linejoin="round"
                        class="ms-2"
                        aria-hidden="true"
                      >
                        <line x1="5" y1="12" x2="19" y2="12"></line>
                        <polyline points="12 5 19 12 12 19"></polyline>
                      </svg>
                    </button>
                  </div>
                </article>
              </div>
            </div>

            <!-- Quiet Helper Strip -->
            <div v-if="filteredLots.length > 0" class="info-strip mt-5">
              <svg
                width="16"
                height="16"
                viewBox="0 0 24 24"
                fill="none"
                stroke="currentColor"
                stroke-width="2"
                stroke-linecap="round"
                stroke-linejoin="round"
                class="info-strip-icon"
                aria-hidden="true"
              >
                <circle cx="12" cy="12" r="10"></circle>
                <line x1="12" y1="16" x2="12" y2="12"></line>
                <line x1="12" y1="8" x2="12.01" y2="8"></line>
              </svg>
              <span>
                Spot counts and hourly rates are shown on each card. Pick any
                open lot to continue to booking.
              </span>
            </div>
          </template>
        </div>
      </section>
    </main>

    <Footer />
  </div>
</template>

<script>
import Navbar from '../components/Navbar.vue';
import Footer from '../components/Footer.vue';
import axios from 'axios';
import { API_BASE_URL } from '../api';

export default {
  name: 'ParkingLotsPage',
  components: {
    Navbar,
    Footer
  },
  data() {
    return {
      searchQuery: '',
      parkingLots: [],
      isLoading: false,
      errorMessage: ''
    };
  },
  computed: {
    filteredLots() {
      if (!this.searchQuery) {
        return this.parkingLots;
      }
      const lowerCaseQuery = this.searchQuery.toLowerCase();
      return this.parkingLots.filter(lot => 
        lot.name.toLowerCase().includes(lowerCaseQuery) ||
        lot.address.toLowerCase().includes(lowerCaseQuery)
      );
    }
  },
  methods: {
    async fetchParkingLots() {
      this.isLoading = true;
      this.errorMessage = '';
      try {
        const token = localStorage.getItem('authToken');
        const response = await axios.get(`${API_BASE_URL}/parking_lots`, {
          headers: token ? { 'Authorization': `Bearer ${token}` } : {}
        });
        this.parkingLots = response.data;
      } catch (error) {
        this.errorMessage = 'Failed to load parking lots. Please try again later.';
        console.error("Error fetching parking lots:", error);
      } finally {
        this.isLoading = false;
      }
    },
    goToBookingPage(lotId) {
      this.$router.push(`/user/booking/${lotId}`);
    }
  },
  mounted() {
    this.fetchParkingLots();
  }
};
</script>

<style scoped>
/* Shell & Design Tokens */
.parking-lots-wrapper {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: #f8fafc;
}

.parking-lots-page {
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
  --success-soft: #f0fdf4;
  --success-border: #bbf7d0;
  --warning: #b45309;
  --warning-soft: #fffbeb;
  --warning-border: #fde68a;
  --danger: #dc2626;
  --danger-soft: #fef2f2;
  --danger-border: #fecaca;
  --radius-card: 16px;
  --radius-btn: 10px;
  --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.04), 0 4px 14px rgba(15, 23, 42, 0.04);
  --shadow-md: 0 10px 28px rgba(15, 23, 42, 0.09);

  flex: 1;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
    'Helvetica Neue', Arial, sans-serif;
  color: var(--text-primary);
  background-color: var(--bg-page);
  overflow-x: clip;
}

/* HERO BANNER (with About.vue background image) */
.hero-banner {
  position: relative;
  overflow: hidden;
  padding: 4.25rem 0 7rem;
  color: #ffffff;
  background-color: #0f172a;
}

.hero-bg-image {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center;
  z-index: 0;
}

.hero-overlay {
  position: absolute;
  inset: 0;
  z-index: 1;
  background: linear-gradient(
    115deg,
    rgba(15, 23, 42, 0.88) 0%,
    rgba(23, 37, 84, 0.78) 52%,
    rgba(30, 58, 138, 0.68) 100%
  );
}

.hero-container {
  position: relative;
  z-index: 2;
}

.hero-eyebrow {
  display: inline-flex;
  align-items: center;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.09em;
  text-transform: uppercase;
  color: #dbeafe;
  background-color: rgba(37, 99, 235, 0.34);
  border: 1px solid rgba(147, 197, 253, 0.42);
  padding: 0.36rem 0.9rem;
  border-radius: 999px;
  margin-bottom: 1.15rem;
}

.hero-title {
  font-size: clamp(2rem, 4.2vw, 3.1rem);
  font-weight: 800;
  line-height: 1.1;
  letter-spacing: -0.025em;
  color: #ffffff;
  margin-bottom: 0.95rem;
}

.hero-subtitle {
  font-size: clamp(0.96rem, 1.3vw, 1.06rem);
  line-height: 1.62;
  color: #e2e8f0;
  max-width: 520px;
}

/* Right Column: Search Bar & Tags */
.hero-right-panel {
  max-width: 540px;
  margin-left: auto;
}

.hero-search-card {
  display: flex;
  align-items: center;
  gap: 0.65rem;
  width: 100%;
  background-color: #ffffff;
  border: 1px solid rgba(255, 255, 255, 0.85);
  border-radius: 14px;
  padding: 0.45rem 0.55rem 0.45rem 1.05rem;
  box-shadow: 0 16px 38px rgba(15, 23, 42, 0.32);
  transition: box-shadow 0.16s ease, border-color 0.16s ease;
}

.hero-search-card:focus-within {
  border-color: #93c5fd;
  box-shadow: 0 0 0 4px rgba(59, 130, 246, 0.34), 0 16px 38px rgba(15, 23, 42, 0.34);
}

.hero-search-icon {
  flex-shrink: 0;
  color: #64748b;
  display: flex;
  align-items: center;
  justify-content: center;
}

.hero-search-card:focus-within .hero-search-icon {
  color: var(--brand-blue);
}

.hero-search-input {
  flex: 1;
  min-width: 0;
  min-height: 44px;
  border: 0;
  outline: none;
  background: transparent;
  font-size: 0.96rem;
  color: var(--text-primary);
  padding: 0.25rem 0.2rem;
}

.hero-search-input::placeholder {
  color: #94a3b8;
}

.hero-search-input::-webkit-search-cancel-button {
  -webkit-appearance: none;
  appearance: none;
}

.hero-clear-btn {
  flex-shrink: 0;
  display: inline-flex;
  align-items: center;
  gap: 0.32rem;
  min-height: 36px;
  padding: 0.35rem 0.78rem;
  border: 1px solid #e2e8f0;
  border-radius: 9px;
  background-color: #f8fafc;
  color: #475569;
  font-size: 0.82rem;
  font-weight: 600;
  transition: background-color 0.15s ease, color 0.15s ease, border-color 0.15s ease;
}

.hero-clear-btn:hover {
  background-color: #e2e8f0;
  border-color: #cbd5e1;
  color: var(--brand-navy);
}

/* Inline Meta Tags under Search Bar */
.hero-meta-tags {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.65rem 1.5rem;
  margin-top: 1.15rem;
  font-size: 0.86rem;
  font-weight: 600;
  color: #f1f5f9;
}

/* OVERLAPPING 4-COLUMN HIGHLIGHTS STRIP */
.highlights-strip-section {
  position: relative;
  z-index: 3;
  margin-top: -3.25rem;
  margin-bottom: 0.25rem;
}

.highlights-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  padding: 1.35rem 1.6rem;
  box-shadow: 0 12px 30px rgba(15, 23, 42, 0.08);
}

.highlight-item {
  display: flex;
  align-items: flex-start;
  gap: 0.85rem;
}

.highlight-icon {
  flex-shrink: 0;
  width: 42px;
  height: 42px;
  border-radius: 11px;
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
  display: flex;
  align-items: center;
  justify-content: center;
}

.highlight-title {
  font-size: 0.94rem;
  font-weight: 700;
  line-height: 1.3;
  color: var(--brand-navy);
  margin-bottom: 0.22rem;
}

.highlight-text {
  font-size: 0.82rem;
  line-height: 1.48;
  color: var(--text-secondary);
}

/* Main Content */
.page-content {
  padding: 1.75rem 0 4rem;
}

/* Results Bar Card (matches Search page) */
.results-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem 1.25rem;
  flex-wrap: wrap;
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: 14px;
  padding: 0.9rem 1.3rem;
  box-shadow: var(--shadow-sm);
}

.results-left {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.6rem 0.95rem;
}

.results-count {
  font-size: 0.93rem;
  line-height: 1.45;
  color: var(--text-secondary);
}

.results-strong {
  font-weight: 700;
  color: var(--brand-navy);
  margin-right: 0.3rem;
}

.results-muted {
  color: var(--text-secondary);
  word-break: break-word;
}

.open-count-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.42rem;
  font-size: 0.79rem;
  font-weight: 600;
  color: #15803d;
  background-color: var(--success-soft);
  border: 1px solid var(--success-border);
  padding: 0.28rem 0.72rem;
  border-radius: 999px;
  white-space: nowrap;
}

.btn-bar-clear {
  border: 1px solid #cbd5e1;
  background-color: #ffffff;
  color: var(--brand-navy);
  font-size: 0.82rem;
  font-weight: 600;
  padding: 0.38rem 0.85rem;
  border-radius: 8px;
  transition: background-color 0.15s ease, border-color 0.15s ease;
}

.btn-bar-clear:hover {
  background-color: #f1f5f9;
  border-color: #94a3b8;
}

/* Status Dots */
.status-dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background-color: currentColor;
  flex-shrink: 0;
}

.dot-open {
  background-color: var(--success);
}

/* Parking Lot Card */
.parking-lot-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  box-shadow: var(--shadow-sm);
  overflow: hidden;
  transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
}

.parking-lot-card:hover {
  transform: translateY(-4px);
  box-shadow: var(--shadow-md);
  border-color: #cbd5e1;
}

.parking-lot-card.is-full {
  background-color: #fcfdfe;
}

.parking-lot-card.is-full:hover {
  transform: translateY(-2px);
}

/* Card Media & Fallback */
.lot-media-wrap {
  position: relative;
  width: 100%;
  aspect-ratio: 16 / 10;
  background:
    radial-gradient(circle at 85% 20%, rgba(37, 99, 235, 0.45), transparent 58%),
    linear-gradient(135deg, #172554 0%, #1e3a8a 100%);
  overflow: hidden;
}

.lot-img-fallback {
  position: absolute;
  inset: 0;
  z-index: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 0.45rem;
}

.fallback-badge {
  width: 48px;
  height: 48px;
  border-radius: 13px;
  background-color: rgba(255, 255, 255, 0.14);
  border: 1.5px solid rgba(255, 255, 255, 0.28);
  color: #ffffff;
  font-size: 1.45rem;
  font-weight: 800;
  display: flex;
  align-items: center;
  justify-content: center;
}

.fallback-label {
  font-size: 0.78rem;
  font-weight: 500;
  letter-spacing: 0.03em;
  color: #bfdbfe;
}

.lot-img {
  position: absolute;
  inset: 0;
  z-index: 2;
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center;
  display: block;
  transition: transform 0.35s ease;
}

.parking-lot-card:hover .lot-img {
  transform: scale(1.04);
}

.parking-lot-card.is-full .lot-img {
  filter: grayscale(25%);
  opacity: 0.92;
}

/* Floating Status Badge */
.card-status-badge {
  position: absolute;
  top: 0.85rem;
  left: 0.85rem;
  z-index: 3;
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.74rem;
  font-weight: 600;
  padding: 0.28rem 0.72rem;
  border-radius: 999px;
  background-color: rgba(255, 255, 255, 0.95);
  border: 1px solid rgba(226, 232, 240, 0.9);
  box-shadow: 0 2px 8px rgba(15, 23, 42, 0.12);
}

.badge-open {
  color: #15803d;
}

.badge-low {
  color: var(--warning);
}

.badge-full {
  color: var(--danger);
}

/* Card Body */
.lot-card-body {
  padding: 1.3rem 1.35rem 1.35rem;
}

.lot-title {
  font-size: 1.12rem;
  font-weight: 700;
  line-height: 1.3;
  color: var(--brand-navy);
  margin-bottom: 0.45rem;
  word-break: break-word;
}

.lot-address {
  display: flex;
  align-items: flex-start;
  gap: 0.42rem;
  font-size: 0.88rem;
  line-height: 1.5;
  color: var(--text-secondary);
  margin-bottom: 1.25rem;
  word-break: break-word;
}

.lot-address-icon {
  color: var(--brand-blue);
  margin-top: 0.2rem;
  flex-shrink: 0;
}

.lot-meta-row {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 0.75rem;
  padding-top: 1rem;
  margin-bottom: 1.15rem;
  border-top: 1px solid #f1f5f9;
}

.price-caption {
  display: block;
  font-size: 0.72rem;
  font-weight: 600;
  letter-spacing: 0.03em;
  text-transform: uppercase;
  color: var(--text-secondary);
  margin-bottom: 0.12rem;
}

.price-value {
  display: inline-flex;
  align-items: baseline;
  gap: 0.12rem;
  line-height: 1.15;
}

.price-amount {
  font-size: 1.35rem;
  font-weight: 700;
  letter-spacing: -0.02em;
  color: var(--brand-navy);
  font-variant-numeric: tabular-nums;
}

.price-unit {
  font-size: 0.84rem;
  font-weight: 500;
  color: var(--text-secondary);
}

.spots-pill {
  display: inline-flex;
  align-items: center;
  font-size: 0.78rem;
  font-weight: 600;
  padding: 0.3rem 0.68rem;
  border-radius: 999px;
  border: 1px solid transparent;
  white-space: nowrap;
}

.spots-open {
  background-color: var(--success-soft);
  border-color: var(--success-border);
  color: #15803d;
}

.spots-low {
  background-color: var(--warning-soft);
  border-color: var(--warning-border);
  color: var(--warning);
}

.spots-full {
  background-color: var(--danger-soft);
  border-color: var(--danger-border);
  color: var(--danger);
}

/* Primary Book Button */
.btn-book {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 44px;
  padding: 0.6rem 1.25rem;
  font-size: 0.93rem;
  font-weight: 600;
  color: #ffffff;
  background-color: var(--brand-blue);
  border: 1px solid var(--brand-blue);
  border-radius: var(--radius-btn);
  box-shadow: 0 2px 6px rgba(37, 99, 235, 0.2);
  transition: background-color 0.15s ease, border-color 0.15s ease,
    box-shadow 0.15s ease;
}

.btn-book:hover:not(:disabled) {
  background-color: var(--brand-blue-hover);
  border-color: var(--brand-blue-hover);
  color: #ffffff;
  box-shadow: 0 4px 10px rgba(37, 99, 235, 0.28);
}

.btn-book:focus-visible {
  outline: none;
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.28);
}

.btn-book:disabled {
  background-color: #e2e8f0;
  border-color: #cbd5e1;
  color: #64748b;
  box-shadow: none;
  cursor: not-allowed;
  opacity: 1;
}

/* States */
.state-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  padding: 4.25rem 1.5rem;
  box-shadow: var(--shadow-sm);
}

.error-state-card {
  padding: 2rem;
}

.state-spinner {
  width: 2.25rem;
  height: 2.25rem;
  color: var(--brand-blue);
}

.empty-icon {
  width: 56px;
  height: 56px;
  border-radius: 14px;
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
  display: flex;
  align-items: center;
  justify-content: center;
}

.state-title {
  font-size: 1.12rem;
  font-weight: 600;
  color: var(--brand-navy);
  margin-bottom: 0.35rem;
}

.state-text {
  font-size: 0.92rem;
  line-height: 1.55;
  color: var(--text-secondary);
  max-width: 420px;
}

.btn-clear-search {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 42px;
  padding: 0.55rem 1.25rem;
  font-size: 0.9rem;
  font-weight: 600;
  color: var(--brand-navy);
  background-color: #ffffff;
  border: 1px solid #cbd5e1;
  border-radius: var(--radius-btn);
  transition: background-color 0.15s ease, border-color 0.15s ease;
}

.btn-clear-search:hover {
  background-color: #f1f5f9;
  border-color: #94a3b8;
  color: var(--brand-navy);
}

.alert-banner {
  display: flex;
  align-items: flex-start;
  gap: 0.85rem;
  padding: 1rem 1.25rem;
  border-radius: 12px;
  border: 1px solid transparent;
}

.alert-banner-danger {
  background-color: var(--danger-soft);
  border-color: var(--danger-border);
  color: #991b1b;
}

.alert-icon {
  color: var(--danger);
  margin-top: 0.12rem;
  flex-shrink: 0;
}

.alert-title {
  display: block;
  font-size: 0.94rem;
  font-weight: 600;
  margin-bottom: 0.15rem;
}

.alert-text {
  font-size: 0.9rem;
  line-height: 1.45;
}

.error-hint {
  margin-top: 0.95rem;
  font-size: 0.86rem;
  color: var(--text-secondary);
}

/* Helper Strip */
.info-strip {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  padding: 0.9rem 1.25rem;
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: 12px;
  font-size: 0.85rem;
  color: var(--text-secondary);
  text-align: center;
}

.info-strip-icon {
  color: var(--brand-blue);
  flex-shrink: 0;
}

/* Responsive Adjustments */
@media (max-width: 991.98px) {
  .hero-banner {
    padding: 3rem 0 5.5rem;
  }

  .hero-right-panel {
    max-width: none;
    margin-left: 0;
  }

  .highlights-strip-section {
    margin-top: -2.75rem;
  }
}

@media (max-width: 575.98px) {
  .hero-banner {
    padding: 2.4rem 0 4.5rem;
  }

  .hero-search-card {
    padding: 0.35rem 0.45rem 0.35rem 0.85rem;
  }

  .hero-search-input {
    font-size: 0.92rem;
  }

  .hero-meta-tags {
    gap: 0.45rem 1rem;
    font-size: 0.82rem;
    margin-top: 1rem;
  }

  .highlights-strip-section {
    margin-top: -2.25rem;
  }

  .highlights-card {
    padding: 1.15rem;
  }

  .page-content {
    padding: 1.4rem 0 3rem;
  }

  .results-bar {
    padding: 0.85rem 1rem;
  }

  .lot-card-body {
    padding: 1.15rem 1.15rem 1.2rem;
  }

  .lot-meta-row {
    flex-wrap: wrap;
    align-items: center;
  }

  .price-amount {
    font-size: 1.25rem;
  }

  .info-strip {
    align-items: flex-start;
    text-align: left;
  }
}
</style>