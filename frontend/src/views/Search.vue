<template>
  <div class="search-page-wrapper">
    <Navbar />

    <main class="search-page">
      <!-- HERO SEARCH BANNER -->
      <section class="hero-search-banner">
        <div class="container position-relative hero-inner text-center">
          <span class="hero-eyebrow mb-3">
            <i class="bi bi-search" aria-hidden="true"></i>
            Search Parking
          </span>

          <h1 class="hero-title">Find Parking Made Easy</h1>
          <p class="hero-subtitle mx-auto">
            Search by location, landmark, or pin code to compare open spots and
            hourly rates.
          </p>

          <!-- Elevated Search Bar -->
          <div class="search-bar-shell mx-auto">
            <label for="destinationSearch" class="visually-hidden">
              Type a location, landmark, or address
            </label>
            <div class="search-bar-flex">
              <div class="search-input-wrap">
                <i
                  class="bi bi-geo-alt-fill search-leading-icon"
                  aria-hidden="true"
                ></i>
                <input
                  id="destinationSearch"
                  type="text"
                  class="form-control hero-search-input"
                  placeholder="Type a location, landmark, or address..."
                  v-model="searchQuery"
                  @keyup.enter="fetchParkingLots"
                />
              </div>

              <button
                class="btn btn-primary btn-find"
                type="button"
                @click="fetchParkingLots"
              >
                <i class="bi bi-search me-2" aria-hidden="true"></i>
                <span>Find Parking</span>
              </button>
            </div>
          </div>

          <!-- Quiet Search Scope Hints -->
          <div class="hero-hints">
            <span class="hero-hint-item">
              <i class="bi bi-check-circle-fill" aria-hidden="true"></i>
              Lot name
            </span>
            <span class="hero-hint-item">
              <i class="bi bi-check-circle-fill" aria-hidden="true"></i>
              Address or area
            </span>
            <span class="hero-hint-item">
              <i class="bi bi-check-circle-fill" aria-hidden="true"></i>
              Pin code
            </span>
          </div>
        </div>
      </section>

      <!-- MAIN RESULTS SECTION -->
      <section class="page-content">
        <div class="container">
          <!-- FILTERS & SORT BAR -->
          <div class="filters-bar mb-4">
            <div class="results-summary">
              <span class="results-count">
                {{ filteredLots.length }}
                {{ filteredLots.length === 1 ? 'parking lot' : 'parking lots' }}
                found
              </span>

              <span v-if="searchQuery" class="results-query">
                for "{{ searchQuery }}"
              </span>

              <span
                v-if="!isLoading && filteredLots.length > 0"
                class="open-summary-pill"
              >
                <span class="status-dot dot-open" aria-hidden="true"></span>
                {{
                  filteredLots.filter(l => l.spotsAvailable > 0).length
                }}
                open now
              </span>
            </div>

            <div class="sort-control">
              <label for="sortBy" class="sort-label mb-0">
                <i class="bi bi-sliders2" aria-hidden="true"></i>
                <span>Sort By</span>
              </label>
              <select
                class="form-select sort-select"
                id="sortBy"
                v-model="sortBy"
              >
                <option value="default">Best Match</option>
                <option value="price_asc">Price: Low to High</option>
                <option value="price_desc">Price: High to Low</option>
                <option value="availability">Most Availability</option>
              </select>
            </div>
          </div>

          <!-- RESULTS AREA -->
          <section class="search-results-list">
            <!-- LOADING STATE -->
            <div v-if="isLoading" class="state-card text-center">
              <div class="spinner-border state-spinner mb-3" role="status">
                <span class="visually-hidden">Loading...</span>
              </div>
              <h2 class="state-title">Searching parking lots...</h2>
              <p class="state-text mx-auto mb-0">
                Please wait while we load the latest spots and prices.
              </p>
            </div>

            <!-- EMPTY STATE -->
            <div
              v-else-if="filteredLots.length === 0 && initialLoadComplete"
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
                    ? 'No results found'
                    : 'No parking lots available right now'
                }}
              </h2>
              <p class="state-text mx-auto mb-0">
                {{
                  searchQuery
                    ? 'No results found. Try a different name, address, or pin code.'
                    : 'We could not find any listings at the moment. Make sure you are signed in and try again.'
                }}
              </p>
              <button
                v-if="searchQuery"
                type="button"
                class="btn btn-clear-search mt-4"
                @click="searchQuery = ''"
              >
                <i class="bi bi-x-circle me-2" aria-hidden="true"></i>
                Clear search
              </button>
            </div>

            <!-- RESULTS GRID -->
            <div v-else-if="filteredLots.length > 0" class="row g-4">
              <div
                v-for="lot in filteredLots"
                :key="lot.id"
                class="col-md-6 col-lg-4"
              >
                <article
                  class="card h-100 search-result-card"
                  :class="{ 'is-full': lot.spotsAvailable === 0 }"
                >
                  <!-- Lot Media with Deep Navy Fallback -->
                  <div class="lot-media-wrap">
                    <div class="lot-img-fallback" aria-hidden="true">
                      <div class="fallback-badge">P</div>
                      <span class="fallback-label">Parking Lot</span>
                    </div>

                    <img
                      v-if="lot.imageUrl"
                      :src="lot.imageUrl"
                      class="lot-img"
                      :alt="lot.name"
                      @error="$event.target.style.display = 'none'"
                    />

                    <!-- Top-left Availability Pill -->
                    <span
                      class="card-status-badge"
                      :class="
                        lot.spotsAvailable === 0
                          ? 'badge-full'
                          : lot.spotsAvailable <= 5
                            ? 'badge-low'
                            : 'badge-open'
                      "
                    >
                      <span class="status-dot" aria-hidden="true"></span>
                      {{
                        lot.spotsAvailable === 0
                          ? 'Full'
                          : lot.spotsAvailable <= 5
                            ? 'Few spots left'
                            : 'Open'
                      }}
                    </span>

                    <!-- Top-right Pin Code Chip (when provided by API) -->
                    <span v-if="lot.pincode" class="pincode-badge">
                      {{ lot.pincode }}
                    </span>
                  </div>

                  <!-- Card Body -->
                  <div class="lot-card-body d-flex flex-column flex-grow-1">
                    <h2 class="lot-title">{{ lot.name }}</h2>

                    <p class="lot-address mb-0">
                      <i class="bi bi-geo-alt-fill" aria-hidden="true"></i>
                      <span>{{ lot.address }}</span>
                    </p>

                    <!-- Compact Capacity Bar (only when totalSpots is returned) -->
                    <div
                      v-if="lot.totalSpots && lot.totalSpots > 0"
                      class="capacity-wrap mt-auto"
                    >
                      <div class="capacity-meta">
                        <span>Availability</span>
                        <span class="capacity-ratio">
                          {{ lot.spotsAvailable }} / {{ lot.totalSpots }} free
                        </span>
                      </div>
                      <div class="capacity-track">
                        <div
                          class="capacity-fill"
                          :class="
                            lot.spotsAvailable === 0
                              ? 'fill-full'
                              : lot.spotsAvailable <= 5
                                ? 'fill-low'
                                : 'fill-open'
                          "
                          :style="{
                            width:
                              Math.min(
                                100,
                                Math.max(
                                  0,
                                  (lot.spotsAvailable / lot.totalSpots) * 100
                                )
                              ) + '%'
                          }"
                        ></div>
                      </div>
                    </div>

                    <!-- Price & Spot Count Row -->
                    <div
                      class="lot-meta-row"
                      :class="{
                        'mt-auto': !(lot.totalSpots && lot.totalSpots > 0)
                      }"
                    >
                      <div class="price-block">
                        <span class="price-caption">Hourly rate</span>
                        <div class="price-value">
                          <span class="price-amount">₹{{ lot.pricePerHour }}</span>
                          <span class="price-unit">/hr</span>
                        </div>
                      </div>

                      <span
                        class="spots-pill"
                        :class="
                          lot.spotsAvailable === 0
                            ? 'spots-full'
                            : lot.spotsAvailable <= 5
                              ? 'spots-low'
                              : 'spots-open'
                        "
                      >
                        {{
                          lot.spotsAvailable > 0
                            ? lot.spotsAvailable === 1
                              ? '1 spot'
                              : `${lot.spotsAvailable} spots`
                            : 'Full'
                        }}
                      </span>
                    </div>

                    <button
                      type="button"
                      class="btn btn-primary btn-book w-100"
                      :disabled="lot.spotsAvailable === 0"
                      @click="goToBookingDetails(lot.id)"
                    >
                      <span>Book Now</span>
                      <i
                        v-if="lot.spotsAvailable > 0"
                        class="bi bi-arrow-right ms-2"
                        aria-hidden="true"
                      ></i>
                    </button>
                  </div>
                </article>
              </div>
            </div>

            <!-- Quiet Helper Strip -->
            <div
              v-if="!isLoading && filteredLots.length > 0"
              class="info-strip mt-5"
            >
              <i class="bi bi-info-circle" aria-hidden="true"></i>
              <span>
                Select any open parking lot to choose your plan, dates, and
                time slot.
              </span>
            </div>
          </section>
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
  name: 'SearchPage',
  components: {
    Navbar,
    Footer
  },
  data() {
    return {
      searchQuery: '',
      sortBy: 'default', 
      isLoading: false,  
      initialLoadComplete: false, 
      parkingLots: [], 
    };
  },
  computed: {
    filteredLots() {
      let lots = [...this.parkingLots];
      
      if (this.searchQuery) {
        const lowerCaseQuery = this.searchQuery.toLowerCase();
        lots = lots.filter(lot => 
          lot.name.toLowerCase().includes(lowerCaseQuery) ||
          lot.address.toLowerCase().includes(lowerCaseQuery) ||
          (lot.pincode && lot.pincode.toLowerCase().includes(lowerCaseQuery))
        );
      }

      switch(this.sortBy) {
        case 'price_asc':
          lots.sort((a, b) => a.pricePerHour - b.pricePerHour);
          break;
        case 'price_desc':
          lots.sort((a, b) => b.pricePerHour - a.pricePerHour);
          break;
        case 'availability':
          lots.sort((a, b) => b.spotsAvailable - a.spotsAvailable);
          break;
      }

      return lots;
    }
  },
  methods: {
    async fetchParkingLots() {
      this.isLoading = true;
      const authToken = localStorage.getItem('authToken'); 

      if (!authToken) {
        console.error("Authentication token not found in localStorage.");
        this.isLoading = false;
        this.initialLoadComplete = true;
        return; 
      }

      try {
        const response = await axios.get('http://127.0.0.1:5000/parking_lots', {
          headers: {
            'Authorization': `Bearer ${authToken}` 
          }
        });
        this.parkingLots = response.data.map(lot => ({
          id: lot.id,
          name: lot.name,
          address: lot.address,
          pricePerHour: lot.price,
          spotsAvailable: lot.available_spots,
          imageUrl: lot.image_url,
          totalSpots: lot.total_spots,
          pincode: lot.pincode
        }));
        this.initialLoadComplete = true;
      } catch (error) {
        console.error("Error fetching parking lots:", error);
        this.parkingLots = []; 
        this.initialLoadComplete = true;
        if (error.response && error.response.status === 401) {
            console.error("Unauthorized: Please log in again.");
        }
      } finally {
        this.isLoading = false;
      }
    },
    goToBookingDetails(lotId) {
      this.$router.push({ name: 'parkingbooking', params: { id: lotId } });
    }
  },
  created() {
    this.fetchParkingLots(); 
  }
};
</script>

<style scoped>
/* Shell & Design Tokens */
.search-page-wrapper {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: #f8fafc;
}

.search-page {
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

/* Hero Search Banner */
.hero-search-banner {
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 390px;
  padding: 4rem 0 4.5rem;
  background-color: var(--brand-navy);
  background-image:
    linear-gradient(
      115deg,
      rgba(23, 37, 84, 0.92) 0%,
      rgba(23, 37, 84, 0.82) 52%,
      rgba(30, 58, 138, 0.72) 100%
    ),
    url('../assets/car-2.jpg');
  background-size: cover;
  background-position: center;
}

.hero-inner {
  z-index: 2;
}

.hero-eyebrow {
  display: inline-flex;
  align-items: center;
  gap: 0.42rem;
  font-size: 0.75rem;
  font-weight: 600;
  letter-spacing: 0.07em;
  text-transform: uppercase;
  color: #bfdbfe;
  background-color: rgba(37, 99, 235, 0.32);
  border: 1px solid rgba(191, 219, 254, 0.3);
  padding: 0.34rem 0.85rem;
  border-radius: 999px;
}

.hero-title {
  font-size: clamp(1.9rem, 3.8vw, 2.85rem);
  font-weight: 700;
  line-height: 1.15;
  letter-spacing: -0.025em;
  color: #ffffff;
  margin-bottom: 0.75rem;
}

.hero-subtitle {
  font-size: clamp(0.95rem, 1.4vw, 1.08rem);
  line-height: 1.6;
  color: #e2e8f0;
  max-width: 560px;
  margin-bottom: 1.9rem;
}

/* Elevated Search Bar */
.search-bar-shell {
  max-width: 720px;
  background-color: #ffffff;
  border: 1px solid rgba(255, 255, 255, 0.65);
  border-radius: 14px;
  padding: 0.45rem;
  box-shadow: 0 18px 40px rgba(15, 23, 42, 0.28);
  transition: box-shadow 0.15s ease;
}

.search-bar-shell:focus-within {
  box-shadow:
    0 0 0 4px rgba(147, 197, 253, 0.38),
    0 18px 40px rgba(15, 23, 42, 0.28);
}

.search-bar-flex {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.search-input-wrap {
  position: relative;
  flex: 1;
  min-width: 0;
}

.search-leading-icon {
  position: absolute;
  left: 0.95rem;
  top: 50%;
  transform: translateY(-50%);
  color: var(--brand-blue);
  font-size: 1rem;
  pointer-events: none;
}

.hero-search-input {
  min-height: 48px;
  padding: 0.65rem 0.9rem 0.65rem 2.6rem;
  font-size: 0.96rem;
  color: var(--text-primary);
  background-color: transparent;
  border: 0;
  border-radius: 10px;
  box-shadow: none;
}

.hero-search-input::placeholder {
  color: #94a3b8;
}

.hero-search-input:focus {
  background-color: transparent;
  box-shadow: none;
  outline: none;
}

.btn-find {
  flex-shrink: 0;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 48px;
  padding: 0.65rem 1.5rem;
  font-size: 0.94rem;
  font-weight: 600;
  color: #ffffff;
  background-color: var(--brand-blue);
  border: 1px solid var(--brand-blue);
  border-radius: var(--radius-btn);
  box-shadow: 0 2px 6px rgba(37, 99, 235, 0.24);
  transition: background-color 0.15s ease, border-color 0.15s ease,
    transform 0.15s ease;
}

.btn-find:hover {
  background-color: var(--brand-blue-hover);
  border-color: var(--brand-blue-hover);
  color: #ffffff;
}

.btn-find:focus-visible {
  outline: none;
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.35);
}

/* Search Scope Hints */
.hero-hints {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: center;
  gap: 0.5rem 1.35rem;
  margin-top: 1.25rem;
}

.hero-hint-item {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.84rem;
  font-weight: 500;
  color: #e2e8f0;
}

.hero-hint-item i {
  color: #4ade80;
  font-size: 0.86rem;
}

/* Main Content */
.page-content {
  padding: 2rem 0 4rem;
}

/* Filters & Sort Bar */
.filters-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  flex-wrap: wrap;
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: 14px;
  padding: 0.95rem 1.25rem;
  box-shadow: var(--shadow-sm);
}

.results-summary {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.45rem 0.65rem;
  font-size: 0.9rem;
  color: var(--text-secondary);
}

.results-count {
  font-weight: 700;
  color: var(--brand-navy);
}

.results-query {
  color: var(--text-secondary);
  word-break: break-word;
}

.open-summary-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.78rem;
  font-weight: 600;
  color: #15803d;
  background-color: var(--success-soft);
  border: 1px solid var(--success-border);
  padding: 0.22rem 0.68rem;
  border-radius: 999px;
  white-space: nowrap;
}

.sort-control {
  display: flex;
  align-items: center;
  gap: 0.6rem;
}

.sort-label {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  font-size: 0.84rem;
  font-weight: 600;
  color: var(--text-secondary);
  white-space: nowrap;
}

.sort-label i {
  color: var(--brand-blue);
}

.sort-select {
  min-width: 175px;
  min-height: 40px;
  font-size: 0.88rem;
  font-weight: 500;
  color: var(--text-primary);
  background-color: #f8fafc;
  border: 1px solid #cbd5e1;
  border-radius: 9px;
  padding: 0.4rem 2rem 0.4rem 0.75rem;
  cursor: pointer;
  transition: border-color 0.15s ease, box-shadow 0.15s ease,
    background-color 0.15s ease;
}

.sort-select:focus {
  background-color: #ffffff;
  border-color: var(--brand-blue);
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.14);
  outline: none;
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

/* Result Card */
.search-result-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  box-shadow: var(--shadow-sm);
  overflow: hidden;
  transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
}

.search-result-card:hover {
  transform: translateY(-4px);
  box-shadow: var(--shadow-md);
  border-color: #cbd5e1;
}

.search-result-card.is-full {
  background-color: #fcfdfe;
}

.search-result-card.is-full:hover {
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

.search-result-card:hover .lot-img {
  transform: scale(1.04);
}

.search-result-card.is-full .lot-img {
  filter: grayscale(25%);
  opacity: 0.92;
}

/* Floating Badges */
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

.pincode-badge {
  position: absolute;
  top: 0.85rem;
  right: 0.85rem;
  z-index: 3;
  font-size: 0.72rem;
  font-weight: 600;
  letter-spacing: 0.03em;
  color: #ffffff;
  background-color: rgba(15, 23, 42, 0.68);
  border: 1px solid rgba(255, 255, 255, 0.22);
  padding: 0.24rem 0.62rem;
  border-radius: 8px;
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
  margin-bottom: 1.1rem;
  word-break: break-word;
}

.lot-address i {
  color: var(--brand-blue);
  font-size: 0.86rem;
  margin-top: 0.2rem;
  flex-shrink: 0;
}

/* Capacity Bar */
.capacity-wrap {
  margin-bottom: 1.05rem;
}

.capacity-meta {
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 0.76rem;
  color: var(--text-secondary);
  margin-bottom: 0.35rem;
}

.capacity-ratio {
  font-weight: 600;
  color: #475569;
  font-variant-numeric: tabular-nums;
}

.capacity-track {
  height: 6px;
  border-radius: 999px;
  background-color: #e2e8f0;
  overflow: hidden;
}

.capacity-fill {
  height: 100%;
  border-radius: 999px;
  transition: width 0.3s ease;
}

.fill-open {
  background-color: var(--success);
}

.fill-low {
  background-color: #d97706;
}

.fill-full {
  background-color: var(--danger);
}

/* Rate & Spot Count Row */
.lot-meta-row {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 0.75rem;
  padding-top: 0.95rem;
  margin-bottom: 1.1rem;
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
  padding: 0.3rem 0.72rem;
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
@media (max-width: 767.98px) {
  .hero-search-banner {
    min-height: 340px;
    padding: 3.25rem 0 3.5rem;
  }

  .filters-bar {
    align-items: stretch;
  }

  .sort-control {
    width: 100%;
    justify-content: space-between;
  }

  .sort-select {
    flex: 1;
    max-width: 240px;
  }
}

@media (max-width: 575.98px) {
  .hero-search-banner {
    padding: 2.75rem 0 3rem;
  }

  .search-bar-flex {
    flex-direction: column;
    align-items: stretch;
  }

  .btn-find {
    width: 100%;
  }

  .hero-hints {
    gap: 0.4rem 1rem;
  }

  .hero-hint-item {
    font-size: 0.8rem;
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