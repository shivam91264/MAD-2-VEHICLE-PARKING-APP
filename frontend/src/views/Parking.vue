<template>
  <div class="parking-lots-wrapper">
    <Navbar />

    <main class="parking-lots-page">
      <!-- PAGE HEADER & SEARCH BAR -->
      <header class="page-header">
        <div class="container">
          <div class="row align-items-end g-4">
            <div class="col-lg-6">
              <span class="eyebrow-badge mb-2">
                <i class="bi bi-geo-alt"></i>
                Browse Lots
              </span>
              <h1 class="page-title">Find a Parking Spot</h1>
              <p class="page-subtitle mb-0">
                Search by lot name or location to check live open spaces and
                hourly rates.
              </p>
            </div>

            <div class="col-lg-6">
              <div class="search-box">
                <label for="lotSearch" class="visually-hidden">
                  Search parking lots by name or location
                </label>
                <div class="input-group custom-search-group">
                  <span class="input-group-text" aria-hidden="true">
                    <i class="bi bi-search"></i>
                  </span>
                  <input
                    id="lotSearch"
                    v-model="searchQuery"
                    type="search"
                    class="form-control search-input"
                    placeholder="Search by lot name or location..."
                    autocomplete="off"
                  />
                </div>
              </div>
            </div>
          </div>
        </div>
      </header>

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
              <i class="bi bi-exclamation-triangle-fill"></i>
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
            <!-- SUMMARY BAR -->
            <div
              v-if="parkingLots.length > 0"
              class="results-bar mb-4"
            >
              <div class="results-count">
                <span class="results-strong">
                  {{ filteredLots.length }}
                  {{ filteredLots.length === 1 ? 'parking lot' : 'parking lots' }}
                </span>
                <span v-if="searchQuery" class="results-muted">
                  matching "{{ searchQuery }}"
                </span>
                <span v-else class="results-muted">
                  listed across all areas
                </span>
              </div>

              <div class="results-meta">
                <span class="open-count-pill">
                  <span class="status-dot dot-open" aria-hidden="true"></span>
                  {{
                    parkingLots.filter(l => l.available_spots > 0).length
                  }}
                  open now
                </span>
              </div>
            </div>

            <!-- EMPTY STATE -->
            <div
              v-if="filteredLots.length === 0"
              class="state-card text-center"
            >
              <div class="empty-icon mx-auto mb-3">
                <i
                  class="bi"
                  :class="searchQuery ? 'bi-search' : 'bi-car-front'"
                ></i>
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
                <i class="bi bi-x-circle me-2"></i>
                Clear search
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
                      <i class="bi bi-geo-alt-fill" aria-hidden="true"></i>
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
                      <i
                        v-if="lot.available_spots > 0"
                        class="bi bi-arrow-right ms-2"
                        aria-hidden="true"
                      ></i>
                    </button>
                  </div>
                </article>
              </div>
            </div>

            <!-- Quiet Helper Strip -->
            <div v-if="filteredLots.length > 0" class="info-strip mt-5">
              <i class="bi bi-info-circle" aria-hidden="true"></i>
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
        const response = await axios.get('http://127.0.0.1:5000/parking_lots', {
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
  --radius-input: 10px;
  --radius-btn: 10px;
  --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.04), 0 4px 14px rgba(15, 23, 42, 0.04);
  --shadow-md: 0 10px 28px rgba(15, 23, 42, 0.09);

  flex: 1;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
    'Helvetica Neue', Arial, sans-serif;
  color: var(--text-primary);
  background-color: var(--bg-page);
  overflow-x: hidden;
}

/* Header Band */
.page-header {
  background-color: var(--bg-card);
  border-bottom: 1px solid var(--border-subtle);
  padding: 2.25rem 0 2.35rem;
}

.eyebrow-badge {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--brand-blue);
  background-color: var(--brand-blue-soft);
  padding: 0.3rem 0.75rem;
  border-radius: 999px;
}

.page-title {
  font-size: clamp(1.6rem, 2.8vw, 2.15rem);
  font-weight: 700;
  line-height: 1.22;
  letter-spacing: -0.02em;
  color: var(--brand-navy);
  margin-bottom: 0.4rem;
}

.page-subtitle {
  font-size: 0.96rem;
  line-height: 1.55;
  color: var(--text-secondary);
  max-width: 520px;
}

/* Search Bar */
.search-box {
  max-width: 480px;
  margin-left: auto;
}

.custom-search-group {
  border-radius: var(--radius-input);
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04);
}

.custom-search-group > .input-group-text {
  background-color: #f8fafc;
  border: 1px solid #cbd5e1;
  border-right: 0;
  color: var(--text-secondary);
  border-top-left-radius: var(--radius-input);
  border-bottom-left-radius: var(--radius-input);
  border-top-right-radius: 0;
  border-bottom-right-radius: 0;
  padding: 0.65rem 0.9rem 0.65rem 1.05rem;
  transition: border-color 0.15s ease, color 0.15s ease;
}

.search-input {
  min-height: 48px;
  font-size: 0.95rem;
  color: var(--text-primary);
  background-color: #ffffff;
  border: 1px solid #cbd5e1;
  border-left: 0;
  border-top-left-radius: 0;
  border-bottom-left-radius: 0;
  border-top-right-radius: var(--radius-input);
  border-bottom-right-radius: var(--radius-input);
  padding: 0.65rem 1rem 0.65rem 0.4rem;
  box-shadow: none;
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

.search-input::placeholder {
  color: #94a3b8;
}

.custom-search-group:focus-within {
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.14);
}

.custom-search-group:focus-within > .input-group-text {
  border-color: var(--brand-blue);
  color: var(--brand-blue);
  background-color: #ffffff;
}

.search-input:focus {
  border-color: var(--brand-blue);
  box-shadow: none;
  outline: none;
}

/* Main Content */
.page-content {
  padding: 2rem 0 4rem;
}

/* Results Summary Bar */
.results-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem 1.25rem;
  flex-wrap: wrap;
}

.results-count {
  font-size: 0.92rem;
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
  gap: 0.45rem;
  font-size: 0.8rem;
  font-weight: 600;
  color: #15803d;
  background-color: var(--success-soft);
  border: 1px solid var(--success-border);
  padding: 0.32rem 0.78rem;
  border-radius: 999px;
  white-space: nowrap;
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

.lot-address i {
  color: var(--brand-blue);
  font-size: 0.86rem;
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
    box-shadow 0.15s ease, transform 0.15s ease;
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
  font-size: 1.45rem;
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

.alert-banner-danger i {
  font-size: 1.15rem;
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

.info-strip i {
  color: var(--brand-blue);
  flex-shrink: 0;
}

/* Responsive Adjustments */
@media (max-width: 991.98px) {
  .search-box {
    max-width: none;
    margin-left: 0;
  }

  .page-header {
    padding: 1.85rem 0 2rem;
  }
}

@media (max-width: 575.98px) {
  .page-header {
    padding: 1.5rem 0 1.65rem;
  }

  .page-content {
    padding: 1.5rem 0 3rem;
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