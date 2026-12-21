<template>
  <div class="lot-details-wrapper">
    <Navbar />

    <main class="lot-details-page">
      <!-- PAGE HEADER -->
      <header class="page-header">
        <div class="container">
          <div class="mb-3">
            <router-link to="/admin/dashboard" class="back-link">
              <i class="bi bi-arrow-left"></i>
              <span>Back to Admin Dashboard</span>
            </router-link>
          </div>

          <div
            v-if="!isLoading && !errorMessage"
            class="header-row"
          >
            <div class="header-main">
              <div class="d-flex align-items-center gap-2 flex-wrap mb-2">
                <span class="role-badge">
                  <i class="bi bi-grid-3x3-gap"></i>
                  Lot Overview
                </span>
                <span
                  v-if="lotDetails.total_spots > 0"
                  class="lot-status-pill"
                  :class="
                    occupiedSpots >= lotDetails.total_spots
                      ? 'pill-full'
                      : Number(occupancyPercentage) >= 75
                        ? 'pill-busy'
                        : 'pill-open'
                  "
                >
                  {{
                    occupiedSpots >= lotDetails.total_spots
                      ? 'Full'
                      : Number(occupancyPercentage) >= 75
                        ? 'Filling up'
                        : 'Open'
                  }}
                </span>
              </div>

              <h1 class="page-title">
                {{ lotDetails.lot_name || 'Parking Lot Details' }}
              </h1>

              <p v-if="lotDetails.address" class="page-subtitle mb-0">
                <i class="bi bi-geo-alt"></i>
                <span>{{ lotDetails.address }}</span>
              </p>
            </div>

            <!-- Optional metadata chips (rendered only when returned by API) -->
            <div
              v-if="
                lotDetails.pincode ||
                (lotDetails.price_per_hour !== undefined &&
                  lotDetails.price_per_hour !== null)
              "
              class="meta-chips"
            >
              <span v-if="lotDetails.pincode" class="meta-chip">
                <i class="bi bi-pin-map"></i>
                <span>{{ lotDetails.pincode }}</span>
              </span>
              <span
                v-if="
                  lotDetails.price_per_hour !== undefined &&
                  lotDetails.price_per_hour !== null
                "
                class="meta-chip meta-chip-price"
              >
                <span class="rupee-symbol" aria-hidden="true">₹</span>
                <span>{{ lotDetails.price_per_hour }} / hr</span>
              </span>
            </div>
          </div>

          <div v-else>
            <span class="role-badge mb-2">
              <i class="bi bi-grid-3x3-gap"></i>
              Lot Overview
            </span>
            <h1 class="page-title mb-1">Parking Lot Details</h1>
            <p class="page-subtitle mb-0">
              View live spot availability and details for this location.
            </p>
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
            <h2 class="state-title">Loading lot details...</h2>
            <p class="state-text mb-0">
              Please wait while we fetch the latest spot statuses.
            </p>
          </div>

          <!-- ERROR STATE -->
          <div v-else-if="errorMessage" class="state-card error-state-card">
            <div class="alert-banner alert-banner-danger mb-4" role="alert">
              <i class="bi bi-exclamation-triangle-fill"></i>
              <div>
                <strong class="alert-title">Could not load lot details</strong>
                <p class="alert-text mb-0">{{ errorMessage }}</p>
              </div>
            </div>
            <router-link to="/admin/dashboard" class="btn btn-back-dashboard">
              <i class="bi bi-arrow-left me-2"></i>
              Back to Admin Dashboard
            </router-link>
          </div>

          <!-- LOT CONTENT -->
          <template v-else>
            <!-- KPI SUMMARY ROW -->
            <section class="mb-4">
              <div class="row g-3 g-md-4">
                <div class="col-6 col-lg-3">
                  <div class="stat-card h-100">
                    <div class="stat-top">
                      <span class="stat-label">Total Spots</span>
                      <div class="stat-icon icon-navy">
                        <i class="bi bi-grid-3x3-gap-fill"></i>
                      </div>
                    </div>
                    <div class="stat-value">
                      {{ lotDetails.total_spots ?? parkingSpots.length }}
                    </div>
                    <p class="stat-hint mb-0">Configured capacity</p>
                  </div>
                </div>

                <div class="col-6 col-lg-3">
                  <div class="stat-card h-100">
                    <div class="stat-top">
                      <span class="stat-label">Available</span>
                      <div class="stat-icon icon-success">
                        <i class="bi bi-check-circle-fill"></i>
                      </div>
                    </div>
                    <div class="stat-value text-success-brand">
                      {{ availableSpots }}
                    </div>
                    <p class="stat-hint mb-0">Ready for parking</p>
                  </div>
                </div>

                <div class="col-6 col-lg-3">
                  <div class="stat-card h-100">
                    <div class="stat-top">
                      <span class="stat-label">Occupied</span>
                      <div class="stat-icon icon-danger">
                        <i class="bi bi-car-front-fill"></i>
                      </div>
                    </div>
                    <div class="stat-value text-danger-brand">
                      {{ occupiedSpots }}
                    </div>
                    <p class="stat-hint mb-0">Currently parked</p>
                  </div>
                </div>

                <div class="col-6 col-lg-3">
                  <div class="stat-card h-100">
                    <div class="stat-top">
                      <span class="stat-label">Occupancy</span>
                      <div class="stat-icon icon-blue">
                        <i class="bi bi-pie-chart-fill"></i>
                      </div>
                    </div>
                    <div class="stat-value text-blue-brand">
                      {{ occupancyPercentage }}%
                    </div>
                    <p class="stat-hint mb-0">Of total capacity</p>
                  </div>
                </div>
              </div>
            </section>

            <!-- OCCUPANCY BAR STRIP -->
            <div
              v-if="lotDetails.total_spots > 0"
              class="occupancy-strip mb-4"
            >
              <div class="occupancy-header">
                <div class="d-flex align-items-center gap-2 flex-wrap">
                  <span class="occupancy-title">Current occupancy</span>
                  <span class="occupancy-percent">
                    {{ occupancyPercentage }}% full
                  </span>
                </div>

                <div class="occupancy-legend">
                  <span class="legend-item">
                    <span class="legend-dot dot-occupied"></span>
                    {{ occupiedSpots }} occupied
                  </span>
                  <span class="legend-item">
                    <span class="legend-dot dot-available"></span>
                    {{ availableSpots }} available
                  </span>
                </div>
              </div>

              <div class="occupancy-track">
                <div
                  class="occupancy-fill"
                  :style="{
                    width:
                      Math.min(
                        100,
                        Math.max(0, Number(occupancyPercentage) || 0)
                      ) + '%'
                  }"
                ></div>
              </div>
            </div>

            <!-- PARKING SPOT STATUS GRID -->
            <section class="grid-card">
              <div class="grid-card-header">
                <div>
                  <div class="d-flex align-items-center gap-2 flex-wrap">
                    <h2 class="section-title mb-0">Parking Spot Status</h2>
                    <span class="count-pill">
                      {{ parkingSpots.length }}
                      {{ parkingSpots.length === 1 ? 'spot' : 'spots' }}
                    </span>
                  </div>
                  <p class="section-subtitle mb-0">
                    Click any spot to check its details. Occupied spots show the
                    vehicle and driver.
                  </p>
                </div>

                <div
                  v-if="parkingSpots.length"
                  class="spot-legend"
                >
                  <span class="legend-pill legend-pill-free">
                    <span class="legend-dot dot-available"></span>
                    Available ({{ availableSpots }})
                  </span>
                  <span class="legend-pill legend-pill-occupied">
                    <span class="legend-dot dot-occupied"></span>
                    Occupied ({{ occupiedSpots }})
                  </span>
                </div>
              </div>

              <div class="grid-card-body">
                <!-- EMPTY STATE -->
                <div
                  v-if="!parkingSpots.length"
                  class="empty-spots text-center"
                >
                  <div class="empty-icon mx-auto mb-3">
                    <i class="bi bi-grid-3x3"></i>
                  </div>
                  <h3 class="state-title">No parking spots to show</h3>
                  <p class="state-text mx-auto mb-0">
                    This lot does not have any spots listed yet. Update the lot
                    from your dashboard to add spots.
                  </p>
                </div>

                <!-- SPOT BAY GRID -->
                <div v-else class="row g-3">
                  <div
                    v-for="spot in parkingSpots"
                    :key="spot.id"
                    class="col-6 col-sm-4 col-md-3 col-lg-2"
                  >
                    <button
                      type="button"
                      class="spot-box w-100 h-100"
                      :class="{
                        'spot-available': spot.status === 'available',
                        'spot-occupied': spot.status === 'occupied',
                        'spot-other':
                          spot.status !== 'available' &&
                          spot.status !== 'occupied'
                      }"
                      @click="showSpotDetails(spot)"
                    >
                      <div class="spot-top-row">
                        <span class="spot-icon-wrap" aria-hidden="true">
                          <i
                            v-if="spot.status === 'occupied'"
                            class="bi bi-car-front-fill"
                          ></i>
                          <i
                            v-else-if="spot.status === 'available'"
                            class="bi bi-check-circle-fill"
                          ></i>
                          <i v-else class="bi bi-circle"></i>
                        </span>
                        <span class="spot-status-dot" aria-hidden="true"></span>
                      </div>

                      <div class="spot-id">{{ spot.spot_number }}</div>

                      <span class="spot-status text-capitalize">
                        {{ spot.status }}
                      </span>

                      <span class="spot-meta text-truncate">
                        <template v-if="spot.status === 'occupied'">
                          {{ spot.Vehicle || 'Click for details' }}
                        </template>
                        <template v-else-if="spot.status === 'available'">
                          Free to park
                        </template>
                        <template v-else>
                          Click for details
                        </template>
                      </span>
                    </button>
                  </div>
                </div>
              </div>

              <div v-if="parkingSpots.length" class="grid-card-footer">
                <i class="bi bi-info-circle"></i>
                <span>
                  Showing {{ parkingSpots.length }}
                  {{ parkingSpots.length === 1 ? 'spot' : 'spots' }}. Click any
                  occupied spot to view the vehicle and driver details.
                </span>
              </div>
            </section>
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

const API_BASE_URL = 'http://127.0.0.1:5000';

export default {
  name: 'LotDetailsPage',
  components: {
    Navbar,
    Footer
  },
  data() {
    return {
      isLoading: false,
      errorMessage: '',
      lotDetails: {}, 
      parkingSpots: []  
    };
  },
  computed: {
    availableSpots() {
      if (!this.parkingSpots) return 0;
      return this.parkingSpots.filter(s => s.status === 'available').length;
    },
    occupiedSpots() {
      if (!this.parkingSpots) return 0;
      return this.parkingSpots.filter(s => s.status === 'occupied').length;
    },
    occupancyPercentage() {
        if (!this.lotDetails.total_spots) return 0;
        return ((this.occupiedSpots / this.lotDetails.total_spots) * 100).toFixed(0);
    }
  },
  methods: {
    getAuthHeaders() {
      const token = localStorage.getItem('authToken');
      return token ? { 'Authorization': `Bearer ${token}` } : {};
    },
    async fetchLotAndSpotDetails(lotId) {
        this.isLoading = true;
        this.errorMessage = '';
        try {
            const headers = this.getAuthHeaders();
            if (!headers.Authorization) {
                this.$router.push('/login');
                return;
            }

            const lotDetailsPromise = axios.get(`${API_BASE_URL}/admin/parking_lots/${lotId}`, { headers });
            const spotStatusPromise = axios.get(`${API_BASE_URL}/admin/all_spot/${lotId}`, { headers });
            const [lotResponse, spotResponse] = await Promise.all([lotDetailsPromise, spotStatusPromise]);
            this.lotDetails = lotResponse.data;
            this.parkingSpots = spotResponse.data;

        } catch (error) {
            console.error("Failed to fetch lot details:", error);
            this.errorMessage = error.response?.data?.msg || "An error occurred while loading lot details.";
        } finally {
            this.isLoading = false;
        }
    },
    showSpotDetails(spot) {
      if (spot.status === 'occupied') {
        const vehicle = spot.Vehicle || 'N/A';
        const user = spot.User || 'N/A';
        alert(`Spot: ${spot.spot_number}\nStatus: Occupied\nVehicle: ${vehicle}\nUser: ${user}`);
      } else {
        alert(`Spot: ${spot.spot_number}\nStatus: Available`);
      }
    }
  },
  created() {
    const lotId = this.$route.params.id;
    if (lotId) {
      this.fetchLotAndSpotDetails(lotId);
    } else {
      this.errorMessage = "No parking lot specified.";
    }
  }
};
</script>

<style scoped>
/* Shell & Design Tokens */
.lot-details-wrapper {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: #f8fafc;
}

.lot-details-page {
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
  padding: 2rem 0 2.25rem;
}

.back-link {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  font-size: 0.9rem;
  font-weight: 500;
  color: var(--text-secondary);
  text-decoration: none;
  transition: color 0.15s ease;
}

.back-link:hover {
  color: var(--brand-blue);
}

.header-row {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 1.25rem;
  flex-wrap: wrap;
}

.header-main {
  min-width: 0;
  flex: 1;
}

.role-badge {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--brand-navy);
  background-color: #eef2ff;
  padding: 0.3rem 0.75rem;
  border-radius: 999px;
}

.lot-status-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.38rem;
  font-size: 0.76rem;
  font-weight: 600;
  padding: 0.25rem 0.7rem;
  border-radius: 999px;
  border: 1px solid transparent;
}

.lot-status-pill::before {
  content: '';
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background-color: currentColor;
}

.pill-open {
  background-color: var(--success-soft);
  color: #15803d;
  border-color: var(--success-border);
}

.pill-busy {
  background-color: var(--warning-soft);
  color: var(--warning);
  border-color: var(--warning-border);
}

.pill-full {
  background-color: var(--danger-soft);
  color: var(--danger);
  border-color: var(--danger-border);
}

.page-title {
  font-size: clamp(1.5rem, 2.6vw, 2rem);
  font-weight: 700;
  line-height: 1.25;
  letter-spacing: -0.02em;
  color: var(--brand-navy);
  margin-bottom: 0.38rem;
  word-break: break-word;
}

.page-subtitle {
  display: flex;
  align-items: flex-start;
  gap: 0.45rem;
  font-size: 0.95rem;
  line-height: 1.5;
  color: var(--text-secondary);
  word-break: break-word;
}

.page-subtitle i {
  color: var(--brand-blue);
  margin-top: 0.16rem;
  flex-shrink: 0;
}

.meta-chips {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.55rem;
}

.meta-chip {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.84rem;
  font-weight: 600;
  color: #475569;
  background-color: #f8fafc;
  border: 1px solid var(--border-subtle);
  padding: 0.42rem 0.8rem;
  border-radius: 10px;
  white-space: nowrap;
}

.meta-chip i {
  color: var(--text-secondary);
}

.meta-chip-price {
  color: var(--brand-navy);
  background-color: var(--brand-blue-soft);
  border-color: #bfdbfe;
}

.rupee-symbol {
  color: var(--brand-blue);
  font-weight: 700;
}

/* Main Content */
.page-content {
  padding: 2rem 0 4rem;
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

.state-title {
  font-size: 1.08rem;
  font-weight: 600;
  color: var(--brand-navy);
  margin-bottom: 0.35rem;
}

.state-text {
  font-size: 0.9rem;
  line-height: 1.5;
  color: var(--text-secondary);
  max-width: 420px;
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
  margin-top: 0.1rem;
  flex-shrink: 0;
}

.alert-title {
  display: block;
  font-size: 0.93rem;
  font-weight: 600;
  margin-bottom: 0.15rem;
}

.alert-text {
  font-size: 0.9rem;
  line-height: 1.45;
}

.btn-back-dashboard {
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
  text-decoration: none;
  transition: background-color 0.15s ease, border-color 0.15s ease;
}

.btn-back-dashboard:hover {
  background-color: #f1f5f9;
  border-color: #94a3b8;
  color: var(--brand-navy);
}

/* KPI Stat Cards */
.stat-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  padding: 1.35rem 1.4rem;
  box-shadow: var(--shadow-sm);
}

.stat-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.5rem;
  margin-bottom: 0.85rem;
}

.stat-label {
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--text-secondary);
}

.stat-icon {
  flex-shrink: 0;
  width: 38px;
  height: 38px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.08rem;
}

.icon-navy {
  background-color: #eef2ff;
  color: var(--brand-navy);
}

.icon-success {
  background-color: var(--success-soft);
  color: var(--success);
}

.icon-danger {
  background-color: var(--danger-soft);
  color: var(--danger);
}

.icon-blue {
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
}

.stat-value {
  font-size: clamp(1.55rem, 2.4vw, 2rem);
  font-weight: 700;
  line-height: 1.15;
  letter-spacing: -0.02em;
  color: var(--brand-navy);
  margin-bottom: 0.25rem;
  font-variant-numeric: tabular-nums;
}

.text-success-brand {
  color: #15803d;
}

.text-danger-brand {
  color: var(--danger);
}

.text-blue-brand {
  color: var(--brand-blue);
}

.stat-hint {
  font-size: 0.82rem;
  color: var(--text-secondary);
}

/* Occupancy Strip */
.occupancy-strip {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  padding: 1.1rem 1.4rem;
  box-shadow: var(--shadow-sm);
}

.occupancy-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem;
  flex-wrap: wrap;
  margin-bottom: 0.7rem;
}

.occupancy-title {
  font-size: 0.88rem;
  font-weight: 600;
  color: var(--text-primary);
}

.occupancy-percent {
  font-size: 0.8rem;
  font-weight: 600;
  color: var(--brand-navy);
  background-color: #f1f5f9;
  padding: 0.18rem 0.6rem;
  border-radius: 999px;
}

.occupancy-legend {
  display: flex;
  align-items: center;
  gap: 1.1rem;
  flex-wrap: wrap;
}

.legend-item {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.82rem;
  font-weight: 500;
  color: var(--text-secondary);
}

.legend-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  flex-shrink: 0;
}

.dot-occupied {
  background-color: var(--danger);
}

.dot-available {
  background-color: var(--success);
}

.occupancy-track {
  height: 8px;
  background-color: #dcfce7;
  border-radius: 999px;
  overflow: hidden;
}

.occupancy-fill {
  height: 100%;
  background: linear-gradient(90deg, #ef4444 0%, #dc2626 100%);
  border-radius: 999px;
  transition: width 0.35s ease;
}

/* Parking Spot Grid Card */
.grid-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  box-shadow: var(--shadow-sm);
  overflow: hidden;
}

.grid-card-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  flex-wrap: wrap;
  padding: 1.4rem 1.6rem;
  border-bottom: 1px solid var(--border-subtle);
}

.section-title {
  font-size: 1.12rem;
  font-weight: 700;
  color: var(--brand-navy);
}

.section-subtitle {
  font-size: 0.88rem;
  color: var(--text-secondary);
  margin-top: 0.22rem;
}

.count-pill {
  font-size: 0.76rem;
  font-weight: 600;
  color: var(--brand-navy);
  background-color: #f1f5f9;
  border: 1px solid var(--border-subtle);
  padding: 0.2rem 0.65rem;
  border-radius: 999px;
}

.spot-legend {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.5rem;
}

.legend-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.42rem;
  font-size: 0.78rem;
  font-weight: 600;
  padding: 0.3rem 0.7rem;
  border-radius: 999px;
  border: 1px solid transparent;
  white-space: nowrap;
}

.legend-pill-free {
  background-color: var(--success-soft);
  border-color: var(--success-border);
  color: #15803d;
}

.legend-pill-occupied {
  background-color: var(--danger-soft);
  border-color: var(--danger-border);
  color: #b91c1c;
}

.grid-card-body {
  padding: 1.5rem 1.6rem;
}

.empty-spots {
  padding: 2.75rem 1rem;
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
  font-size: 1.5rem;
}

/* Interactive Parking Bay Cards */
.spot-box {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  text-align: left;
  background-color: #ffffff;
  border: 1px solid var(--border-subtle);
  border-top: 3px solid #cbd5e1;
  border-radius: 12px;
  padding: 0.9rem 0.95rem 0.85rem;
  cursor: pointer;
  appearance: none;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
  transition: transform 0.16s ease, box-shadow 0.16s ease,
    border-color 0.16s ease, background-color 0.16s ease;
}

.spot-box:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 18px rgba(15, 23, 42, 0.08);
}

.spot-box:focus-visible {
  outline: none;
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.28);
}

.spot-available {
  border-color: var(--success-border);
  border-top-color: var(--success);
  background-color: #fcfefd;
}

.spot-available:hover {
  border-color: #86efac;
  border-top-color: var(--success);
  background-color: var(--success-soft);
}

.spot-occupied {
  border-color: var(--danger-border);
  border-top-color: var(--danger);
  background-color: #fffdfd;
}

.spot-occupied:hover {
  border-color: #fca5a5;
  border-top-color: var(--danger);
  background-color: var(--danger-soft);
}

.spot-other {
  border-color: var(--border-subtle);
  border-top-color: #64748b;
}

.spot-top-row {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 0.6rem;
}

.spot-icon-wrap {
  width: 30px;
  height: 30px;
  border-radius: 8px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 0.92rem;
}

.spot-available .spot-icon-wrap {
  background-color: var(--success-soft);
  color: var(--success);
}

.spot-occupied .spot-icon-wrap {
  background-color: var(--danger-soft);
  color: var(--danger);
}

.spot-other .spot-icon-wrap {
  background-color: #f1f5f9;
  color: #64748b;
}

.spot-status-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
}

.spot-available .spot-status-dot {
  background-color: var(--success);
}

.spot-occupied .spot-status-dot {
  background-color: var(--danger);
}

.spot-other .spot-status-dot {
  background-color: #94a3b8;
}

.spot-id {
  font-size: 1.08rem;
  font-weight: 700;
  color: var(--brand-navy);
  line-height: 1.25;
  letter-spacing: -0.01em;
  font-variant-numeric: tabular-nums;
  margin-bottom: 0.32rem;
  word-break: break-word;
}

.spot-status {
  display: inline-block;
  font-size: 0.7rem;
  font-weight: 600;
  padding: 0.16rem 0.5rem;
  border-radius: 999px;
  margin-bottom: 0.5rem;
}

.spot-available .spot-status {
  background-color: var(--success-soft);
  color: #15803d;
}

.spot-occupied .spot-status {
  background-color: var(--danger-soft);
  color: #b91c1c;
}

.spot-other .spot-status {
  background-color: #f1f5f9;
  color: #475569;
}

.spot-meta {
  display: block;
  width: 100%;
  font-size: 0.75rem;
  font-weight: 500;
  color: var(--text-secondary);
  margin-top: auto;
  padding-top: 0.45rem;
  border-top: 1px dashed #e2e8f0;
}

/* Grid Footer */
.grid-card-footer {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.9rem 1.6rem;
  background-color: #f8fafc;
  border-top: 1px solid var(--border-subtle);
  font-size: 0.82rem;
  color: var(--text-secondary);
}

.grid-card-footer i {
  color: var(--brand-blue);
  flex-shrink: 0;
}

/* Responsive Adjustments */
@media (max-width: 767.98px) {
  .page-header {
    padding: 1.5rem 0 1.75rem;
  }

  .header-row {
    align-items: flex-start;
  }

  .page-content {
    padding: 1.5rem 0 3rem;
  }

  .stat-card {
    padding: 1.1rem 1rem;
  }

  .stat-icon {
    width: 34px;
    height: 34px;
    font-size: 0.98rem;
  }

  .grid-card-header,
  .grid-card-body {
    padding: 1.25rem;
  }

  .grid-card-footer {
    align-items: flex-start;
    padding: 0.85rem 1.25rem;
  }
}

@media (max-width: 420px) {
  .stat-label {
    font-size: 0.78rem;
  }

  .stat-hint {
    font-size: 0.75rem;
  }

  .spot-box {
    padding: 0.8rem 0.75rem 0.75rem;
  }
}
</style>